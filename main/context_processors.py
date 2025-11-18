from .models import OrganizationInfo


def org_info(request):
    """Make organization info available to all templates"""
    org_info = OrganizationInfo.objects.first()
    return {'org_info': org_info}
