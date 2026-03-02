from dataclasses import dataclass
from django.db.models import Q
from django.db import OperationalError, ProgrammingError
from apps.news.models import Post, Tag, Banner, Quote, Infographic, VirtualTour 
from apps.education.models import ( Program, AdmissionRule, AdmissionForm, AdmissionCommitteeContact, FAQDocument ) 
from apps.about.models import ( MissionValue, Rector, UniversityStructure, TrusteesCouncil, History, HistoryImage, PublicDocument ) 
from apps.students.models import ( Schedule, LibraryLinks, Gallery, Alumni, Vacancies, Employers, StudentOrganization, EducationProcess ) 
from apps.science.models import ( Event, EventDocument, Department, DepartmentDocument, ScienceSections, ProjectDocuments, Projects ) 
from apps.pribatgu.models import Institution, InstitutionPage, InstitutionDocument 
from apps.avn.models import AVNLink 
from apps.documents.models import Document, AntiCorruptionPolicy

@dataclass
class SearchResult:
    type: str
    id: int
    title: str
    description: str | None
    url: str
    frontend_url: str | None


class GlobalSearchService:
    MIN_QUERY_LENGTH = 2
    DEFAULT_LIMIT = 20
    SUPPORTED_LANGS = {"ru", "en", "ky"}

    SEARCH_MODELS = [
        {"model": Document, "type": "document", "url": "/documents/{id}/"},
        {"model": AntiCorruptionPolicy, "type": "policy", "url": "/documents/anti_corruption/{id}/"},
        {"model": AVNLink, "type": "avn_link", "url": "/avn/{id}/"},
        {"model": Event, "type": "event", "url": "/science/events/{id}/"},
        {"model": ScienceSections, "type": "science_section", "url": "/science/sections/{id}/"},
        {"model": Projects, "type": "project", "url": "/science/projects/{id}/"},
        {"model": ProjectDocuments, "type": "project_document", "url": "/science/project_documents/{id}/"},
        {"model": EventDocument, "type": "event_document", "url": "/science/event_documents/{id}/"},
        {"model": Department, "type": "department", "url": "/science/departments/{id}/"},
        {"model": DepartmentDocument, "type": "department_document", "url": "/science/department_documents/{id}/"},
        {"model": Program, "type": "program", "url": "/education/programs/{id}/"},
        {"model": AdmissionRule, "type": "admission_rule", "url": "/education/admission_rules/{id}/"},
        {"model": AdmissionForm, "type": "admission_form", "url": "/education/admission_forms/{id}/"},
        {"model": AdmissionCommitteeContact, "type": "admission_contact", "url": "/education/admission_contacts/{id}/"},
        {"model": FAQDocument, "type": "faq", "url": "/education/faq/{id}/"},
        {"model": Tag, "type": "tag", "url": "/news/tags/{id}/"},
        {"model": Banner, "type": "banner", "url": "/news/banners/{id}/"},
        {"model": Quote, "type": "quote", "url": "/news/quotes/{id}/"},
        {"model": Infographic, "type": "infographic", "url": "/news/infographics/{id}/"},
        {"model": VirtualTour, "type": "virtual_tour", "url": "/news/virtual_tours/{id}/"},
        {"model": Post, "type": "news", "url": "/news/posts/{id}/"},
        {"model": Schedule, "type": "schedule", "url": "/students/schedules/{id}/"},
        {"model": LibraryLinks, "type": "library_link", "url": "/students/library_links/{id}/"},
        {"model": Gallery, "type": "gallery", "url": "/students/gallery/{id}/"},
        {"model": Alumni, "type": "alumni", "url": "/students/alumni/{id}/"},
        {"model": Vacancies, "type": "vacancy", "url": "/students/vacancies/{id}/"},
        {"model": Employers, "type": "employer", "url": "/students/employers/{id}/"},
        {"model": EducationProcess, "type": "education_process", "url": "/students/education_processes/{id}/"},
        {"model": StudentOrganization, "type": "student_organization", "url": "/students/student_organizations/{id}/"},
        {"model": Institution, "type": "institution", "url": "/pribatgu/institutions/{id}/"},
        {"model": InstitutionPage, "type": "institution_page", "url": "/pribatgu/institution_pages/{id}/"},
        {"model": InstitutionDocument, "type": "institution_document", "url": "/pribatgu/institution-documents/{id}/"},
        {"model": MissionValue, "type": "mission_value", "url": "/about/mission-values/{id}/"},
        {"model": Rector, "type": "rector", "url": "/about/rectors/{id}/"},
        {"model": UniversityStructure, "type": "university_structure", "url": "/about/university_structure/{id}/"},
        {"model": TrusteesCouncil, "type": "trustee", "url": "/about/trustees_council/{id}/"},
        {"model": History, "type": "history", "url": "/about/history/{id}/"},
        {"model": HistoryImage, "type": "history_image", "url": "/about/history_images/{id}/"},
        {"model": PublicDocument, "type": "public_document", "url": "/about/public_documents/{id}/"},
    ]

    FALLBACK_TITLE_FIELDS = {
        "education_process": "name",
    }

    def search(self, query: str, lang: str = "ru", limit: int = DEFAULT_LIMIT, type_filter: str | None = None):
        query = query.strip()

        if len(query) < self.MIN_QUERY_LENGTH:
            return []

        if lang not in self.SUPPORTED_LANGS:
            lang = "ru"

        if not limit or limit <= 0:
            limit = self.DEFAULT_LIMIT

        results = []

        models_to_search = self.SEARCH_MODELS

        if type_filter:
            models_to_search = [m for m in self.SEARCH_MODELS if m["type"] == type_filter]
            if not models_to_search:
                return []

        per_model = max(limit // len(models_to_search), 1)

        for config in models_to_search:
            try:
                results.extend(
                    self._search_model(config, query, lang, per_model)
                )
            except Exception:
                continue  # одна модель не должна ломать весь поиск

        return results[:limit]

    def _search_model(self, config, query, lang, limit):
        model = config["model"]
        result_type = config["type"]

        try:
            model_fields = [f.name for f in model._meta.get_fields()]
        except Exception:
            return []

        # ---- TITLE ----
        possible_title_fields = [f"title_{lang}", f"name_{lang}", "title", "name"]
        title_field = next((f for f in possible_title_fields if f in model_fields), None)

        if not title_field and result_type in self.FALLBACK_TITLE_FIELDS:
            fallback = self.FALLBACK_TITLE_FIELDS[result_type]
            if fallback in model_fields:
                title_field = fallback

        if not title_field:
            char_fields = [
                f.name for f in model._meta.get_fields()
                if hasattr(f, "get_internal_type") and
                f.get_internal_type() in ("CharField", "TextField")
            ]
            title_field = char_fields[0] if char_fields else None

        if not title_field:
            return []

        # ---- DESCRIPTION ----
        possible_description_fields = [
            f"description_{lang}",
            f"content_{lang}",
            "description",
            "content",
            "summary",
        ]
        description_field = next(
            (f for f in possible_description_fields if f in model_fields),
            None
        )

        try:
            filters = Q(**{f"{title_field}__icontains": query})
            if description_field:
                filters |= Q(**{f"{description_field}__icontains": query})

            qs = model.objects.filter(filters)[:limit]
        except (OperationalError, ProgrammingError):
            return []
        except Exception:
            return []

        results = []

        for obj in qs:
            try:
                frontend_url = getattr(obj, "frontend_url", None)
                url_to_send = frontend_url or config["url"].format(id=obj.id)

                results.append(
                    SearchResult(
                        type=result_type,
                        id=obj.id,
                        title=getattr(obj, title_field, ""),
                        description=getattr(obj, description_field, None)
                        if description_field else None,
                        url=url_to_send,
                        frontend_url=frontend_url
                    )
                )
            except Exception:
                continue

        return results