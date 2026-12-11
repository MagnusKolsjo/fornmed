"""
robots.txt: sökrobotar får läsa källorna och registret men inte söksidans
resultat. Varje kombination av fråga, år, plats och källsamling är en egen
adress, så en robot som följer filterlänkarna hittar i praktiken oändligt
många sidor, och varje sida är en sökning i söktjänsten.
"""

from django.http import HttpResponse
from django.views.decorators.cache import cache_control

from . import sokning

# Sekunder mellan förfrågningar för de robotar som respekterar Crawl-delay
FORDROJNING = 5


@cache_control(max_age=86400, public=True)
def robots_txt(request):
    rader = ["User-agent: *", "Disallow: /admin/", "Disallow: /statistik/"]
    soksida = sokning.soksidans_url()
    if soksida:
        # Söksidan utan parametrar får läsas; resultaten får det inte.
        # Både /sok? och /sok/? förekommer, eftersom /sok omdirigeras till /sok/.
        utan_snedstreck = soksida.rstrip("/")
        rader += [f"Disallow: {utan_snedstreck}?", f"Disallow: {utan_snedstreck}/?"]
    rader.append(f"Crawl-delay: {FORDROJNING}")
    return HttpResponse("\n".join(rader) + "\n", content_type="text/plain; charset=utf-8")
