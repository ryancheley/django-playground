from django.contrib import admin

from core.admin import BaseModelAdmin

from .models import Conference, Division, Player, Season, SweaterType, Team, TeamSeason


@admin.register(Player)
class PlayerAdmin(BaseModelAdmin):
    pass


@admin.register(SweaterType)
class SweaterTypeAdmin(BaseModelAdmin):
    pass


@admin.register(TeamSeason)
class TeamSeasonAdmin(BaseModelAdmin):
    pass


@admin.register(Team)
class TeamAdmin(BaseModelAdmin):
    pass


@admin.register(Season)
class SeasonAdmin(BaseModelAdmin):
    pass


@admin.register(Conference)
class ConferenceAdmin(BaseModelAdmin):
    fields = [
        "id",
        "name",
        "created_by",
        "create_timestamp",
        "modified_by",
        "modify_timestamp",
    ]
    readonly_fields = (
        "id",
        "created_by",
        "create_timestamp",
        "modified_by",
        "modify_timestamp",
    )


@admin.register(Division)
class DivisionAdmin(BaseModelAdmin):
    pass
