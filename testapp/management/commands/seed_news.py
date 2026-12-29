from datetime import timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone

from testapp.models import Article, Category


CATEGORIES = [
    {
        'name': 'News',
        'slug': 'news',
        'description': 'Global headlines, national affairs, weather alerts, and breaking developments curated by the Abhi News desk.',
        'accent_color': '#c1121f',
        'is_poster_layout': False,
        'order': 1,
    },
    {
        'name': 'Movies',
        'slug': 'movies',
        'description': 'Box office buzz, upcoming theatrical releases, behind-the-scenes stories, and cinema reviews from Indian and global film.',
        'accent_color': '#b45309',
        'is_poster_layout': True,
        'order': 2,
    },
    {
        'name': 'Sports',
        'slug': 'sports',
        'description': 'Match reports, tournament previews, athlete profiles, and standout moments across cricket, football, hockey, and badminton.',
        'accent_color': '#0f766e',
        'is_poster_layout': False,
        'order': 3,
    },
]


def _seed_articles(now):
    return [
        # --- NEWS ---
        {
            'slug': 'fifa-world-cup-2026-trophy-arrives-in-india',
            'category_slug': 'news',
            'title': 'FIFA World Cup 2026 Trophy Arrives in India Amid Nationwide Fan Excitement',
            'summary': 'Football enthusiasts across the country gathered to welcome the iconic trophy as part of its global tour ahead of the 2026 tournament.',
            'content': (
                'The FIFA World Cup 2026 Trophy has officially arrived in India, sparking celebrations among football fans, youth academies, and former internationals. The stop forms part of the trophy\'s multi-continent promotional tour building momentum ahead of the expanded 48-team championship.\n\n'
                'Public showcase events are scheduled to give thousands of supporters an up-close look at one of sport\'s most recognizable prizes. Organizers emphasized grassroots participation, hosting interactive clinics alongside the main exhibition to inspire young players.\n\n'
                'Indian football administrators noted that high-profile international events continue to raise the profile of the sport domestically, with rising viewership and expanding community leagues across major cities and smaller towns alike.\n\n'
                'Security and crowd-management teams coordinated closely with city authorities to ensure smooth entry for registered visitors throughout the exhibition window.'
            ),
            'image_path': 'images/news3.webp',
            'image_alt': 'Golden championship trophy illuminated on a dark studio pedestal',
            'author': 'Rohan Kulkarni',
            'is_featured': True,
            'is_breaking': True,
            'views_count': 2840,
            'published_at': now - timedelta(hours=2),
        },
        {
            'slug': 'us-military-launches-airstrikes-in-syria',
            'category_slug': 'news',
            'title': 'US Military Launches Airstrikes in Syria Amid Heightened Regional Tensions',
            'summary': 'Defense officials reported targeted strikes aimed at militant infrastructure while diplomatic channels monitor the broader security outlook.',
            'content': (
                'The United States military carried out a series of airstrikes against targeted sites in Syria, according to defense briefings outlining the operation. Officials described the mission as focused on disrupting armed groups operating in the region.\n\n'
                'International observers and neighboring capitals responded cautiously, urging restraint and emphasizing the importance of protecting civilian infrastructure and humanitarian corridors.\n\n'
                'Global energy and shipping analysts are watching regional developments closely, though early assessments indicated limited immediate disruption to major commercial trade routes.\n\n'
                'Further updates are expected as defense ministries and international agencies review the aftermath and assess next steps.'
            ),
            'image_path': 'images/news1.webp',
            'image_alt': 'US Air Force fighter jet flying against a dark night sky',
            'author': 'Ananya Deshmukh',
            'is_featured': False,
            'is_breaking': True,
            'views_count': 2195,
            'published_at': now - timedelta(hours=6),
        },
        {
            'slug': 'tropical-cyclone-koji-leaves-thousands-without-power-in-australia',
            'category_slug': 'news',
            'title': 'Tropical Cyclone Koji Leaves Thousands Without Power in Australia',
            'summary': 'High winds and heavy coastal rainfall disrupted electricity networks and transport links as emergency crews work to restore service.',
            'content': (
                'Emergency response teams across affected parts of Australia are working around the clock after Tropical Cyclone Koji swept ashore, bringing intense gusts, torrential downpours, and localized flooding.\n\n'
                'Utility providers reported that thousands of households and businesses lost electricity as fallen trees and debris damaged overhead lines. Priority restoration efforts are concentrated on hospitals, water-treatment facilities, and major transport corridors.\n\n'
                'Meteorological agencies advised residents to stay clear of swollen waterways and downed cables while cleanup crews assess coastal infrastructure.\n\n'
                'Community shelters opened their doors to displaced families, with local volunteers assisting in distributing supplies and helping residents prepare for gradual recovery over the coming days.'
            ),
            'image_path': 'images/news2.jpg',
            'image_alt': 'Tropical cyclone storm clouds viewed from the International Space Station',
            'author': 'Meera Nair',
            'is_featured': False,
            'is_breaking': True,
            'views_count': 1760,
            'published_at': now - timedelta(hours=11),
        },
        {
            'slug': 'digital-newsrooms-reshape-daily-journalism-across-india',
            'category_slug': 'news',
            'title': 'How Independent Digital Newsrooms Are Reshaping Daily Journalism',
            'summary': 'Fast, mobile-first reporting and reader-supported editorial standards are changing how audiences follow local, national, and global stories.',
            'content': (
                'Across India and around the world, readers increasingly expect clear, fast, and accessible news updates that fit naturally into busy daily routines. Independent digital portals are responding with sharper headlines, concise explainers, and distraction-free reading layouts.\n\n'
                'Rather than chasing volume alone, many modern editorial teams emphasize context: connecting breaking headlines to background facts, data points, and follow-up reporting so audiences come away informed rather than overwhelmed.\n\n'
                'Interactive features such as reader comments, curated newsletters, and topic-specific channels help build stronger two-way communities around trustworthy coverage.'
            ),
            'image_path': 'images/news4.jpg',
            'image_alt': 'Overhead view of a modern circular digital broadcast newsroom',
            'author': 'Abhi News Desk',
            'is_featured': False,
            'is_breaking': False,
            'views_count': 980,
            'published_at': now - timedelta(days=2),
        },
        # --- MOVIES ---
        {
            'slug': 'maalik-box-office-blockbuster-review',
            'category_slug': 'movies',
            'title': 'Maalik Storms the Box Office With Intense Drama and Acclaimed Performances',
            'summary': 'Driven by a gripping screen presence from Rajkummar Rao, Maalik has emerged as a standout blockbuster drawing packed cinema halls.',
            'content': (
                'Maalik has cemented its status as a major box office blockbuster, winning strong word of mouth for its gritty atmosphere, razor-sharp pacing, and powerhouse central performance by Rajkummar Rao.\n\n'
                'Audiences praised the film\'s bold visual style and layered storytelling, noting that its dramatic stakes feel grounded even during high-intensity sequences. Multiplexes and single-screen theaters alike reported strong repeat attendance through the opening stretch.\n\n'
                'Critics highlighted the cinematography, background score, and tight editing as key reasons the film stays compelling from the opening frame to its finale.'
            ),
            'image_path': 'images/Maalik.jpg',
            'image_alt': 'Maalik movie poster featuring Rajkummar Rao',
            'author': 'Vikram Joshi',
            'is_featured': True,
            'is_breaking': False,
            'views_count': 3120,
            'published_at': now - timedelta(hours=5),
        },
        {
            'slug': '120-bahadur-tribute-to-indian-army-courage',
            'category_slug': 'movies',
            'title': '120 Bahadur Brings an Inspiring Chapter of Indian Army Valour to the Big Screen',
            'summary': 'Rooted in remarkable real-world courage, the war drama captures the camaraderie, resolve, and sacrifice of soldiers defending the nation.',
            'content': (
                '120 Bahadur pays stirring tribute to the bravery of the Indian Army, dramatizing an extraordinary stand defined by discipline, brotherhood, and unwavering resolve in harsh mountain terrain.\n\n'
                'From meticulous costume and production design to evocative soundscapes, the filmmakers focused heavily on authenticity. Early reactions to its striking theatrical poster emphasize the ensemble cast and emotional scale of the story.\n\n'
                'War dramas with deep human grounding continue to resonate strongly with Indian audiences, and 120 Bahadur is already among the most discussed titles on cinema calendars.'
            ),
            'image_path': 'images/120 Bahadur.jpg',
            'image_alt': '120 Bahadur movie poster depicting Indian Army soldiers',
            'author': 'Priya Sharma',
            'is_featured': False,
            'is_breaking': True,
            'views_count': 2480,
            'published_at': now - timedelta(hours=14),
        },
        {
            'slug': 'war-2-high-octane-action-spectacle',
            'category_slug': 'movies',
            'title': 'War 2 Raises the Stakes With High-Octane Action and Star-Studded Face-Off',
            'summary': 'With sweeping aerial stunts and spy-thriller energy, War 2 delivers one of the biggest theatrical showdowns in recent Indian cinema.',
            'content': (
                'War 2 expands the spy-action universe on a grand cinematic scale, pairing sleek international locations with ambitious stunt choreography and an electric on-screen rivalry.\n\n'
                'Backed by Yash Raj Films and directed by Ayan Mukerji, the film puts spectacle front and center while weaving brisk espionage twists throughout its runtime.\n\n'
                'Fan anticipation around the action franchise remains sky-high, with audiences eager for big-screen thrills alongside upcoming franchise announcements including ongoing buzz around KGF 3.'
            ),
            'image_path': 'images/War 2.jpg',
            'image_alt': 'War 2 movie poster featuring action leads',
            'author': 'Vikram Joshi',
            'is_featured': False,
            'is_breaking': False,
            'views_count': 2675,
            'published_at': now - timedelta(days=1, hours=4),
        },
        {
            'slug': 'akhanda-2-grand-scale-sequel-buzz',
            'category_slug': 'movies',
            'title': 'Akhanda 2 Ignites Mass Cinema Buzz Ahead of Worldwide Release',
            'summary': 'Larger-than-life visuals, mythic intensity, and thunderous fan expectations propel Akhanda 2 to the top of pan-Indian watchlists.',
            'content': (
                'Akhanda 2 is generating massive anticipation across domestic and overseas markets, promising the signature larger-than-life energy and high-drama storytelling that turned its predecessor into a crowd favorite.\n\n'
                'The theatrical artwork teases a sweeping visual canvas infused with traditional motifs and fierce action set pieces designed for cheering auditoriums.\n\n'
                'With global distribution already drawing packed fan clubs, the sequel stands alongside other headline-grabbing projects and early chatter around future blockbusters like KGF 3.'
            ),
            'image_path': 'images/Akhanda 2.jpg',
            'image_alt': 'Akhanda 2 movie poster with dramatic fiery backdrop',
            'author': 'Karthik Reddy',
            'is_featured': False,
            'is_breaking': False,
            'views_count': 1940,
            'published_at': now - timedelta(days=1, hours=18),
        },
        # --- SPORTS ---
        {
            'slug': 'cricket-remains-indias-most-watched-sport',
            'category_slug': 'sports',
            'title': 'Why Cricket Continues to Dominate as India\'s Most Watched Game',
            'summary': 'From packed stadium nights to thriving digital streams, cricket unites generations of fans across Test matches, ODIs, and T20 thrillers.',
            'content': (
                'Cricket remains India\'s most widely watched and passionately followed sport, drawing record television and digital audiences across international bilateral series, marquee tournaments, and franchise leagues.\n\n'
                'The blend of classic red-ball strategy and fast-paced T20 drama keeps both longtime purists and younger viewers engaged. Local coaching academies and street tournaments ensure a deep pipeline of emerging talent from every corner of the country.\n\n'
                'As broadcast technology adds deeper analytics and multi-language commentary, the fan experience continues to grow more immersive every season.'
            ),
            'image_path': 'images/cricket.jpg',
            'image_alt': 'Test cricket match underway at Wankhede Stadium in Mumbai',
            'author': 'Siddharth Verma',
            'is_featured': True,
            'is_breaking': False,
            'views_count': 2990,
            'published_at': now - timedelta(hours=8),
        },
        {
            'slug': 'ronaldo-legacy-global-football-icon',
            'category_slug': 'sports',
            'title': 'Football Fans Celebrate Ronaldo\'s Enduring Legacy on the World Stage',
            'summary': 'Relentless discipline, landmark goal records, and global inspiration keep Cristiano Ronaldo at the center of football conversations.',
            'content': (
                'Decades into a remarkable career, Cristiano Ronaldo remains one of football\'s most celebrated and debated icons, admired for his longevity, athletic preparation, and knack for delivering in decisive moments.\n\n'
                'From unforgettable European nights to international milestones, his influence reaches far beyond the pitch, inspiring millions of young athletes around the world to value consistency and work ethic.\n\n'
                'With global enthusiasm surging ahead of the 2026 World Cup cycle, football communities across India continue to expand viewership and late-night watch parties.'
            ),
            'image_path': 'images/football.jpg',
            'image_alt': 'Illuminated football stadium glowing blue under the night sky',
            'author': 'Arjun Menon',
            'is_featured': False,
            'is_breaking': False,
            'views_count': 2540,
            'published_at': now - timedelta(hours=20),
        },
        {
            'slug': 'hockey-heritage-and-modern-revival-in-india',
            'category_slug': 'sports',
            'title': 'Hockey\'s Proud Heritage and Modern Revival Inspire a New Generation',
            'summary': 'Widely cherished as India\'s iconic field game, hockey is winning back headlines through sharp athleticism and international resilience.',
            'content': (
                'Deeply woven into India\'s sporting heritage, field hockey is enjoying a vibrant revival powered by upgraded turf arenas, structured youth development, and disciplined tactical play.\n\n'
                'High-intensity matches showcase remarkable stick skill, sprint speed, and teamwork, captivating both seasoned supporters and first-time spectators discovering the sport online.\n\n'
                'Coaches emphasize that consistent grassroots investment is key to sustaining podium ambitions and expanding participation across schools and universities.'
            ),
            'image_path': 'images/hockey.jpg',
            'image_alt': 'Field hockey players competing on blue turf in front of a packed crowd',
            'author': 'Neha Kapoor',
            'is_featured': False,
            'is_breaking': False,
            'views_count': 1310,
            'published_at': now - timedelta(days=1, hours=9),
        },
        {
            'slug': 'badminton-surges-across-indian-courts',
            'category_slug': 'sports',
            'title': 'Badminton Participation Surges as Community Courts Fill Every Evening',
            'summary': 'Accessible, fast, and intensely competitive, badminton has become one of India\'s fastest-growing recreational and competitive sports.',
            'content': (
                'Indoor and outdoor badminton courts across Indian cities are busier than ever as players of all ages embrace the sport for both fitness and thrilling rallies.\n\n'
                'Major international medals achieved by Indian shuttlers over the past decade have sparked a lasting wave of academy enrollments, turning weekend hobbyists into passionate tournament followers.\n\n'
                'With compact equipment needs and social doubles formats, badminton continues to bridge neighborhood fitness and elite competitive ambition.'
            ),
            'image_path': 'images/badminton.webp',
            'image_alt': 'Close-up of a badminton shuttlecock resting on a racket string bed',
            'author': 'Siddharth Verma',
            'is_featured': False,
            'is_breaking': False,
            'views_count': 1125,
            'published_at': now - timedelta(days=2, hours=5),
        },
    ]


class Command(BaseCommand):
    help = 'Seed ABHI NEWS categories and initial articles using existing static images (idempotent).'

    def handle(self, *args, **options):
        now = timezone.now()
        cat_map = {}

        for data in CATEGORIES:
            category, created = Category.objects.update_or_create(
                slug=data['slug'],
                defaults={
                    'name': data['name'],
                    'description': data['description'],
                    'accent_color': data['accent_color'],
                    'is_poster_layout': data['is_poster_layout'],
                    'order': data['order'],
                },
            )
            cat_map[category.slug] = category
            action = 'Created' if created else 'Updated'
            self.stdout.write(f'{action} category: {category.name}')

        created_count = 0
        updated_count = 0
        for item in _seed_articles(now):
            category = cat_map[item.pop('category_slug')]
            slug = item.pop('slug')
            _, created = Article.objects.update_or_create(
                slug=slug,
                defaults={**item, 'category': category, 'status': Article.Status.PUBLISHED},
            )
            if created:
                created_count += 1
            else:
                updated_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f'Seed complete: {created_count} articles created, {updated_count} updated.'
            )
        )
