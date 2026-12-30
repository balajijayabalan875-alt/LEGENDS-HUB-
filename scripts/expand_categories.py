import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "personalities.json"

NEW_ENTRIES = [
    # Scientists and Inventors (+6 -> 15)
    ("Louis Pasteur", "27 December 1822", "28 September 1895", "French", "Dole, France", "Chemist and Microbiologist", "Scientists and Inventors", "Pioneered vaccination, microbial fermentation, and pasteurization."),
    ("Michael Faraday", "22 September 1791", "25 August 1867", "British", "Newington Butts, England", "Physicist and Chemist", "Scientists and Inventors", "Discovered electromagnetic induction and the laws of electrolysis."),
    ("Richard Feynman", "11 May 1918", "15 February 1988", "American", "New York City, United States", "Theoretical Physicist", "Scientists and Inventors", "Nobel laureate for quantum electrodynamics and famed educator."),
    ("Alexander Fleming", "6 August 1881", "11 March 1955", "Scottish", "Lochfield, Scotland", "Physician and Microbiologist", "Scientists and Inventors", "Discovered penicillin, the world's first broadly effective antibiotic."),
    ("Rosalind Franklin", "25 July 1920", "16 April 1958", "British", "London, England", "Chemist and X-ray Crystallographer", "Scientists and Inventors", "Captured Photo 51, revealing the double-helix structure of DNA."),
    ("Jagadish Chandra Bose", "30 November 1858", "23 November 1937", "Indian", "Mymensingh, Bengal", "Physicist and Biologist", "Scientists and Inventors", "Pioneered radio and microwave optics and invented the crescograph."),

    # Indian Freedom Fighters (+9 -> 15)
    ("Bal Gangadhar Tilak", "23 July 1856", "1 August 1920", "Indian", "Ratnagiri, Maharashtra, India", "Nationalist and Freedom Fighter", "Indian Freedom Fighters", "Declared 'Swaraj is my birthright and I shall have it!'."),
    ("Lala Lajpat Rai", "28 January 1865", "17 November 1928", "Indian", "Dhudike, Punjab, India", "Freedom Fighter and Author", "Indian Freedom Fighters", "Known as 'Punjab Kesari', a key leader of the Lal-Bal-Pal trio."),
    ("Sarojini Naidu", "13 February 1879", "2 March 1949", "Indian", "Hyderabad, India", "Poet and Freedom Fighter", "Indian Freedom Fighters", "Known as the 'Nightingale of India' and first female Governor in independent India."),
    ("Mangal Pandey", "19 July 1827", "8 April 1857", "Indian", "Nagwa, Uttar Pradesh, India", "Soldier and Freedom Fighter", "Indian Freedom Fighters", "Sparked the Indian Rebellion of 1857 at Barrackpore."),
    ("Annie Besant", "1 October 1847", "20 September 1933", "British-Indian", "London, England", "Socialist, Theosophist, and Freedom Fighter", "Indian Freedom Fighters", "Co-founded the Home Rule League and became President of the Indian National Congress."),
    ("Alluri Sitarama Raju", "4 July 1897", "7 May 1924", "Indian", "Pandrangi, Andhra Pradesh, India", "Revolutionary Freedom Fighter", "Indian Freedom Fighters", "Led the Rampa Rebellion of 1922 against British colonial rule."),
    ("Khudiram Bose", "3 December 1889", "11 August 1908", "Indian", "Mohobani, Bengal, India", "Revolutionary Freedom Fighter", "Indian Freedom Fighters", "One of the youngest martyrs of the Indian independence movement at age 18."),
    ("Maulana Abul Kalam Azad", "11 November 1888", "22 February 1958", "Indian", "Mecca", "Scholar and Freedom Fighter", "Indian Freedom Fighters", "Independent India's first Minister of Education; honoured with Bharat Ratna."),
    ("Dadabhai Naoroji", "4 September 1825", "30 June 1917", "Indian", "Navsari, Gujarat, India", "Political Leader and Economist", "Indian Freedom Fighters", "Known as the 'Grand Old Man of India'; first Asian elected to the British Parliament."),

    # World Leaders (+9 -> 15)
    ("George Washington", "22 February 1732", "14 December 1799", "American", "Westmoreland County, Virginia, USA", "Statesman and Military General", "World Leaders", "First President of the United States and Founding Father."),
    ("Franklin D. Roosevelt", "30 January 1882", "12 April 1945", "American", "Hyde Park, New York, USA", "Statesman", "World Leaders", "32nd US President who led the nation through the Great Depression and WWII."),
    ("John F. Kennedy", "29 May 1917", "22 November 1963", "American", "Brookline, Massachusetts, USA", "Statesman", "World Leaders", "35th US President who championed the Apollo Moon landing."),
    ("Barack Obama", "4 August 1961", None, "American", "Honolulu, Hawaii, USA", "Attorney and Statesman", "World Leaders", "44th US President and 2009 Nobel Peace Prize laureate."),
    ("Jacinda Ardern", "26 July 1980", None, "New Zealander", "Hamilton, New Zealand", "Politician", "World Leaders", "40th Prime Minister of New Zealand, praised for crisis leadership."),
    ("Mikhail Gorbachev", "2 March 1931", "30 August 2022", "Soviet-Russian", "Privolnoye, Soviet Union", "Statesman", "World Leaders", "Last leader of the Soviet Union; awarded the 1990 Nobel Peace Prize."),
    ("Charles de Gaulle", "22 November 1890", "9 November 1970", "French", "Lille, France", "Army Officer and Statesman", "World Leaders", "Led Free France during WWII and founded the French Fifth Republic."),
    ("Mustafa Kemal Atatürk", "1881", "10 November 1938", "Turkish", "Salonica, Ottoman Empire", "Field Marshal and Statesman", "World Leaders", "Founding father and first President of the Republic of Turkey."),
    ("Kofi Annan", "8 April 1938", "18 August 2018", "Ghanaian", "Kumasi, Ghana", "Diplomat", "World Leaders", "7th Secretary-General of the United Nations and 2001 Nobel Peace Prize laureate."),

    # Indian Political Leaders (+7 -> 15)
    ("Rajendra Prasad", "3 December 1884", "28 February 1963", "Indian", "Ziradei, Bihar, India", "Lawyer and Statesman", "Indian Political Leaders", "First President of the Republic of India (1950–1962)."),
    ("Sarvepalli Radhakrishnan", "5 September 1888", "17 April 1975", "Indian", "Thiruttani, Tamil Nadu, India", "Philosopher and Statesman", "Indian Political Leaders", "2nd President of India; his birthday is celebrated as Teachers' Day."),
    ("P. V. Narasimha Rao", "28 June 1921", "23 December 2004", "Indian", "Laknepally, Telangana, India", "Lawyer and Statesman", "Indian Political Leaders", "9th Prime Minister of India who ushered in the 1991 economic liberalization."),
    ("Manmohan Singh", "26 September 1932", "26 December 2024", "Indian", "Gah, Punjab", "Economist and Statesman", "Indian Political Leaders", "13th Prime Minister of India and architect of India's 1991 economic reforms."),
    ("Narendra Modi", "17 September 1950", None, "Indian", "Vadnagar, Gujarat, India", "Statesman", "Indian Political Leaders", "14th and current Prime Minister of India since 2014."),
    ("Pranab Mukherjee", "11 December 1935", "31 August 2020", "Indian", "Mirati, West Bengal, India", "Statesman", "Indian Political Leaders", "13th President of India and Bharat Ratna recipient."),
    ("Sushma Swaraj", "14 February 1952", "6 August 2019", "Indian", "Ambala, Haryana, India", "Politician and Lawyer", "Indian Political Leaders", "Former Minister of External Affairs of India, renowned for public diplomacy."),

    # Sportspersons (+1 -> 15)
    ("Dhyan Chand", "29 August 1905", "3 December 1979", "Indian", "Prayagraj, Uttar Pradesh, India", "Field Hockey Player", "Sportspersons", "Won three Olympic gold medals (1928, 1932, 1936); known as 'The Wizard'."),

    # Indian Actors (+5 -> 15)
    ("Dilip Kumar", "11 December 1922", "7 July 2021", "Indian", "Peshawar", "Actor", "Indian Actors", "Known as the 'Tragedy King' of Hindi cinema; Dadasaheb Phalke Awardee."),
    ("Aamir Khan", "14 March 1965", None, "Indian", "Mumbai, Maharashtra, India", "Actor and Filmmaker", "Indian Actors", "Starred in Lagaan, Taare Zameen Par, 3 Idiots, and Dangal."),
    ("Salman Khan", "27 December 1965", None, "Indian", "Indore, Madhya Pradesh, India", "Actor and Producer", "Indian Actors", "One of Hindi cinema's biggest box office stars."),
    ("Hrithik Roshan", "10 January 1974", None, "Indian", "Mumbai, Maharashtra, India", "Actor", "Indian Actors", "Renowned for his acting, dancing, and action roles in Hindi cinema."),
    ("Deepika Padukone", "5 January 1986", None, "Indian", "Copenhagen, Denmark", "Actress", "Indian Actors", "Leading Indian actress known for Padmaavat, Piku, and Kalki 2898 AD."),

    # International Actors (+4 -> 15)
    ("Al Pacino", "25 April 1940", None, "American", "New York City, USA", "Actor", "International Actors", "Academy Award-winning star of The Godfather and Scent of a Woman."),
    ("Robert De Niro", "17 August 1943", None, "American", "New York City, USA", "Actor and Producer", "International Actors", "Two-time Academy Award winner for The Godfather Part II and Raging Bull."),
    ("Denzel Washington", "28 December 1954", None, "American", "Mount Vernon, New York, USA", "Actor and Director", "International Actors", "Two-time Academy Award winner for Glory and Training Day."),
    ("Christian Bale", "30 January 1974", None, "British", "Haverfordwest, Wales", "Actor", "International Actors", "Academy Award winner known for The Dark Knight trilogy and The Fighter."),

    # Malayalam Cinema Personalities (+9 -> 15)
    ("Prem Nazir", "7 April 1926", "16 January 1989", "Indian", "Chirayinkeezhu, Kerala, India", "Actor", "Malayalam Cinema Personalities", "Evergreen hero of Malayalam cinema; Guinness record for most lead roles (700+)."),
    ("Sathyan", "9 November 1912", "15 June 1971", "Indian", "Thiruvananthapuram, Kerala, India", "Actor", "Malayalam Cinema Personalities", "Pioneer of realistic acting in Malayalam cinema."),
    ("Suresh Gopi", "26 June 1958", None, "Indian", "Alappuzha, Kerala, India", "Actor and Politician", "Malayalam Cinema Personalities", "National Film Award-winning actor known for Kaliyattam and Commissioner."),
    ("Dulquer Salmaan", "28 July 1986", None, "Indian", "Kochi, Kerala, India", "Actor and Producer", "Malayalam Cinema Personalities", "Pan-Indian star known for Charlie, Mahanati, and Sita Ramam."),
    ("Prithviraj Sukumaran", "16 October 1982", None, "Indian", "Thiruvananthapuram, Kerala, India", "Actor, Director, and Producer", "Malayalam Cinema Personalities", "Starred in Aadujeevitham and directed Lucifer."),
    ("Manju Warrier", "10 September 1978", None, "Indian", "Nagercoil, Tamil Nadu, India", "Actress", "Malayalam Cinema Personalities", "Celebrated actress known as the 'Lady Superstar' of Malayalam cinema."),
    ("Urvashi", "25 January 1969", None, "Indian", "Thiruvananthapuram, Kerala, India", "Actress", "Malayalam Cinema Personalities", "National Film Award-winning actress with 6 Kerala State Film Awards."),
    ("Jagathy Sreekumar", "5 January 1951", None, "Indian", "Thiruvananthapuram, Kerala, India", "Actor", "Malayalam Cinema Personalities", "Legendary comedian and character actor who appeared in over 1,500 films."),
    ("K. G. George", "24 May 1946", "24 September 2023", "Indian", "Thiruvalla, Kerala, India", "Film Director", "Malayalam Cinema Personalities", "Master filmmaker of Yavanika, Panchavadi Palam, and Adaminte Vaariyellu."),

    # Musicians and Singers (+4 -> 15)
    ("Bob Dylan", "24 May 1941", None, "American", "Duluth, Minnesota, USA", "Singer-Songwriter", "Musicians and Singers", "Awarded the 2016 Nobel Prize in Literature for his poetic songwriting."),
    ("Adele", "5 May 1988", None, "British", "London, England", "Singer-Songwriter", "Musicians and Singers", "16-time Grammy winner known for 21, 25, and Skyfall."),
    ("K. S. Chithra", "27 July 1963", None, "Indian", "Thiruvananthapuram, Kerala, India", "Playback Singer", "Musicians and Singers", "6-time National Film Award winner; Padma Bhushan recipient."),
    ("S. P. Balasubrahmanyam", "4 June 1946", "25 September 2020", "Indian", "Nellore, Andhra Pradesh, India", "Playback Singer", "Musicians and Singers", "Recorded over 40,000 songs in 16 Indian languages; Padma Vibhushan."),

    # Artists and Painters (+7 -> 15)
    ("Rembrandt", "15 July 1606", "4 October 1669", "Dutch", "Leiden, Netherlands", "Painter and Printmaker", "Artists and Painters", "Master of the Dutch Golden Age; painted The Night Watch."),
    ("Salvador Dalí", "11 May 1904", "23 January 1989", "Spanish", "Figueres, Spain", "Surrealist Painter", "Artists and Painters", "Icon of Surrealism; painted The Persistence of Memory."),
    ("Raphael", "1483", "6 April 1520", "Italian", "Urbino, Italy", "Painter and Architect", "Artists and Painters", "High Renaissance master; painted The School of Athens."),
    ("Johannes Vermeer", "October 1632", "December 1675", "Dutch", "Delft, Netherlands", "Painter", "Artists and Painters", "Painted Girl with a Pearl Earring."),
    ("Amrita Sher-Gil", "30 January 1913", "5 December 1941", "Hungarian-Indian", "Budapest, Hungary", "Painter", "Artists and Painters", "Pioneer of modern Indian art."),
    ("Jamini Roy", "11 April 1887", "24 April 1972", "Indian", "Beliatore, West Bengal, India", "Painter", "Artists and Painters", "Celebrated for his Kalighat-inspired modernist paintings; Padma Bhushan."),
    ("Nandalal Bose", "3 December 1882", "16 April 1966", "Indian", "Munger, Bihar, India", "Painter", "Artists and Painters", "Illustrated the original manuscript of the Constitution of India."),

    # Business Leaders (+9 -> 15)
    ("Jeff Bezos", "12 January 1964", None, "American", "Albuquerque, New Mexico, USA", "Entrepreneur", "Business Leaders", "Founder of Amazon and Blue Origin."),
    ("Mukesh Ambani", "19 April 1957", None, "Indian", "Aden, Yemen", "Business Magnate", "Business Leaders", "Chairman and Managing Director of Reliance Industries."),
    ("N. R. Narayana Murthy", "20 August 1946", None, "Indian", "Shidlaghatta, Karnataka, India", "Industrialist", "Business Leaders", "Co-founder of Infosys; Padma Vibhushan recipient."),
    ("Azim Premji", "24 July 1945", None, "Indian", "Mumbai, Maharashtra, India", "Business Tycoon and Philanthropist", "Business Leaders", "Former Chairman of Wipro and one of India's greatest philanthropists."),
    ("Satya Nadella", "19 August 1967", None, "Indian-American", "Hyderabad, India", "Technology Executive", "Business Leaders", "Chairman and CEO of Microsoft; Padma Bhushan recipient."),
    ("Kiran Mazumdar-Shaw", "23 March 1953", None, "Indian", "Bengaluru, Karnataka, India", "Biotech Entrepreneur", "Business Leaders", "Founder of Biocon Limited; Padma Bhushan recipient."),
    ("J. R. D. Tata", "29 July 1904", "29 November 1993", "Indian", "Paris, France", "Aviator and Industrialist", "Business Leaders", "Founded India's first commercial airline (Air India); Bharat Ratna."),
    ("Mark Zuckerberg", "14 May 1984", None, "American", "White Plains, New York, USA", "Entrepreneur", "Business Leaders", "Co-founder and CEO of Meta Platforms (Facebook)."),
    ("Henry Ford", "30 July 1863", "7 April 1947", "American", "Greenfield Township, Michigan, USA", "Industrialist", "Business Leaders", "Founder of Ford Motor Company and pioneer of the assembly line."),

    # Mathematicians (+10 -> 15)
    ("Euclid", "c. 300 BCE", "c. 260 BCE", "Greek", "Alexandria", "Mathematician", "Mathematicians", "Father of Geometry; authored 'Elements'."),
    ("Archimedes", "c. 287 BCE", "c. 212 BCE", "Greek", "Syracuse, Sicily", "Mathematician and Physicist", "Mathematicians", "Greatest mathematician of antiquity; discovered principles of buoyancy and levers."),
    ("Leonhard Euler", "15 April 1707", "18 September 1783", "Swiss", "Basel, Switzerland", "Mathematician and Physicist", "Mathematicians", "Pioneered graph theory, topology, and modern mathematical notation."),
    ("Pierre-Simon Laplace", "23 March 1749", "5 March 1827", "French", "Beaumont-en-Auge, France", "Mathematician and Astronomer", "Mathematicians", "Formulated the Laplace transform and celestial mechanics."),
    ("Brahmagupta", "c. 598 CE", "c. 668 CE", "Indian", "Bhillamala, Rajasthan, India", "Mathematician and Astronomer", "Mathematicians", "First to give rules for computing with zero."),
    ("Bhaskara II", "1114 CE", "1185 CE", "Indian", "Bijapur, Karnataka, India", "Mathematician and Astronomer", "Mathematicians", "Authored Lilavati and Siddhanta Shiromani."),
    ("David Hilbert", "23 January 1862", "14 February 1943", "German", "Königsberg", "Mathematician", "Mathematicians", "Formulated Hilbert's 23 problems shaping 20th-century mathematics."),
    ("Emmy Noether", "23 March 1882", "14 April 1935", "German", "Erlangen, Germany", "Mathematician", "Mathematicians", "Proved Noether's theorem, fundamental to modern physics and abstract algebra."),
    ("John von Neumann", "28 December 1903", "8 February 1957", "Hungarian-American", "Budapest, Hungary", "Mathematician and Computer Scientist", "Mathematicians", "Designed the von Neumann computer architecture and game theory."),
    ("Maryam Mirzakhani", "12 May 1977", "14 July 2017", "Iranian", "Tehran, Iran", "Mathematician", "Mathematicians", "First woman to win the Fields Medal (2014)."),

    # Philosophers (+10 -> 15)
    ("Plato", "c. 428 BCE", "c. 348 BCE", "Greek", "Athens, Greece", "Philosopher", "Philosophers", "Founded the Academy in Athens; authored The Republic."),
    ("Immanuel Kant", "22 April 1724", "12 February 1804", "German", "Königsberg", "Philosopher", "Philosophers", "Authored Critique of Pure Reason."),
    ("René Descartes", "31 March 1596", "11 February 1650", "French", "La Haye en Touraine, France", "Philosopher and Mathematician", "Philosophers", "Declared 'Cogito, ergo sum' (I think, therefore I am)."),
    ("Friedrich Nietzsche", "15 October 1844", "25 August 1900", "German", "Röcken, Prussia", "Philosopher", "Philosophers", "Authored Thus Spoke Zarathustra."),
    ("John Locke", "29 August 1632", "28 October 1704", "English", "Wrington, England", "Philosopher", "Philosophers", "Father of Liberalism; influenced modern constitutional democracy."),
    ("Jean-Jacques Rousseau", "28 June 1712", "2 July 1778", "Genevan", "Geneva", "Philosopher", "Philosophers", "Authored The Social Contract."),
    ("Chanakya", "c. 375 BCE", "c. 283 BCE", "Indian", "Takshashila", "Philosopher and Royal Advisor", "Philosophers", "Authored the Arthashastra; mentor to Chandragupta Maurya."),
    ("Sri Aurobindo", "15 August 1872", "5 December 1950", "Indian", "Kolkata, India", "Philosopher and Yogi", "Philosophers", "Developed Integral Yoga and authored The Life Divine."),
    ("Bertrand Russell", "18 May 1872", "2 February 1970", "British", "Trellech, Wales", "Philosopher and Logician", "Philosophers", "Nobel Prize in Literature (1950); co-authored Principia Mathematica."),
    ("Voltaire", "21 November 1694", "30 May 1778", "French", "Paris, France", "Writer and Philosopher", "Philosophers", "Champion of freedom of speech and Enlightenment thought."),

    # Social Reformers (+8 -> 15)
    ("Vinoba Bhave", "11 September 1895", "15 November 1982", "Indian", "Gagode, Maharashtra, India", "Social Reformer", "Social Reformers", "Initiated the Bhoodan (Land Gift) Movement; Bharat Ratna."),
    ("Baba Amte", "26 December 1914", "9 February 2008", "Indian", "Hinganghat, Maharashtra, India", "Social Worker", "Social Reformers", "Founded Anandwan for leprosy patients; Padma Vibhushan."),
    ("Pandita Ramabai", "23 April 1858", "5 April 1922", "Indian", "Canara, Karnataka, India", "Social Reformer and Educator", "Social Reformers", "Championed women's rights and education in 19th-century India."),
    ("Periyar E. V. Ramasamy", "17 September 1879", "24 December 1973", "Indian", "Erode, Tamil Nadu, India", "Social Activist", "Social Reformers", "Founded the Self-Respect Movement."),
    ("Dayananda Saraswati", "12 February 1824", "30 October 1883", "Indian", "Tankara, Gujarat, India", "Philosopher and Reformer", "Social Reformers", "Founded the Arya Samaj in 1875."),
    ("Kandukuri Veeresalingam", "16 April 1848", "27 May 1919", "Indian", "Rajahmundry, Andhra Pradesh, India", "Social Reformer and Writer", "Social Reformers", "Father of the Telugu Renaissance and champion of widow remarriage."),
    ("Dhondo Keshav Karve", "18 April 1858", "9 November 1962", "Indian", "Sheravali, Maharashtra, India", "Social Reformer", "Social Reformers", "Founded India's first women's university (SNDT); Bharat Ratna."),
    ("Gopal Krishna Gokhale", "9 May 1866", "19 February 1915", "Indian", "Kotluk, Maharashtra, India", "Social Reformer and Statesman", "Social Reformers", "Founded the Servants of India Society; political mentor to Gandhi."),

    # Humanitarians (+10 -> 15)
    ("Albert Schweitzer", "14 January 1875", "4 September 1965", "Alsatian-French", "Kaysersberg", "Physician and Humanitarian", "Humanitarians", "1952 Nobel Peace Prize laureate for his hospital in Lambaréné."),
    ("Clara Barton", "25 December 1821", "12 April 1912", "American", "Oxford, Massachusetts, USA", "Nurse and Humanitarian", "Humanitarians", "Founded the American Red Cross."),
    ("Henri Dunant", "8 May 1828", "30 October 1910", "Swiss", "Geneva, Switzerland", "Humanitarian", "Humanitarians", "Co-founded the Red Cross; first Nobel Peace Prize laureate (1901)."),
    ("Desmond Tutu", "7 October 1931", "26 December 2021", "South African", "Klerksdorp, South Africa", "Anglican Bishop and Activist", "Humanitarians", "1984 Nobel Peace Prize laureate for opposing apartheid."),
    ("Jane Addams", "6 September 1860", "21 May 1935", "American", "Cedarville, Illinois, USA", "Social Worker and Reformer", "Humanitarians", "Co-founded Hull House; 1931 Nobel Peace Prize laureate."),
    ("Eleanor Roosevelt", "11 October 1884", "7 November 1962", "American", "New York City, USA", "Diplomat and Activist", "Humanitarians", "Chaired the drafting of the Universal Declaration of Human Rights."),
    ("Harriet Tubman", "c. 1822", "10 March 1913", "American", "Dorchester County, Maryland, USA", "Abolitionist", "Humanitarians", "Led enslaved people to freedom via the Underground Railroad."),
    ("medha-patkar", "1 December 1954", None, "Indian", "Mumbai, Maharashtra, India", "Social Activist", "Humanitarians", "Founder of the Narmada Bachao Andolan."),
    ("Verghese Kurien", "26 November 1921", "9 September 2012", "Indian", "Kozhikode, Kerala, India", "Social Entrepreneur", "Humanitarians", "Father of the White Revolution (Operation Flood) in India."),
    ("Sudha Murty", "19 August 1950", None, "Indian", "Shiggaon, Karnataka, India", "Author and Philanthropist", "Humanitarians", "Former Chairperson of Infosys Foundation; Padma Bhushan."),

    # Space Scientists and Astronauts (+9 -> 15)
    ("Buzz Aldrin", "20 January 1930", None, "American", "Glen Ridge, New Jersey, USA", "Astronaut", "Space Scientists and Astronauts", "Second human to walk on the Moon (Apollo 11, 1969)."),
    ("Sally Ride", "26 May 1951", "23 July 2012", "American", "Los Angeles, California, USA", "Astronaut and Physicist", "Space Scientists and Astronauts", "First American woman in space (1983)."),
    ("Valentina Tereshkova", "6 March 1937", None, "Soviet-Russian", "Bolshoye Maslennikovo, Russia", "Cosmonaut", "Space Scientists and Astronauts", "First woman in space (Vostok 6, 1963)."),
    ("Satish Dhawan", "25 September 1920", "3 January 2002", "Indian", "Srinagar, India", "Aerospace Engineer", "Space Scientists and Astronauts", "Father of experimental fluid dynamics in India; former ISRO Chairman."),
    ("K. Sivan", "14 April 1957", None, "Indian", "Saralkalvilai, Tamil Nadu, India", "Aerospace Engineer", "Space Scientists and Astronauts", "Former ISRO Chairman who led Chandrayaan-2."),
    ("S. Somanath", "July 1963", None, "Indian", "Thuravoor, Alappuzha, Kerala, India", "Aerospace Engineer", "Space Scientists and Astronauts", "ISRO Chairman during the historic Chandrayaan-3 lunar south pole landing."),
    ("Carl Sagan", "9 November 1934", "20 December 1996", "American", "Brooklyn, New York, USA", "Astronomer and Planetary Scientist", "Space Scientists and Astronauts", "Created Cosmos and popularized astronomy worldwide."),
    ("Edwin Hubble", "20 November 1889", "28 September 1953", "American", "Marshfield, Missouri, USA", "Astronomer", "Space Scientists and Astronauts", "Proved the universe is expanding; Hubble Space Telescope is named after him."),
    ("Subrahmanyan Chandrasekhar", "19 October 1910", "21 August 1995", "Indian-American", "Lahore", "Astrophysicist", "Space Scientists and Astronauts", "1983 Nobel Prize in Physics for the Chandrasekhar limit."),

    # Technology Pioneers (+9 -> 15)
    ("Steve Wozniak", "11 August 1950", None, "American", "San Jose, California, USA", "Computer Engineer", "Technology Pioneers", "Co-founded Apple Computer and designed the Apple I and Apple II."),
    ("Dennis Ritchie", "9 September 1941", "12 October 2011", "American", "Bronxville, New York, USA", "Computer Scientist", "Technology Pioneers", "Created the C programming language and co-created Unix."),
    ("Ken Thompson", "4 February 1943", None, "American", "New Orleans, Louisiana, USA", "Computer Scientist", "Technology Pioneers", "Co-created Unix, B, and the Go programming language."),
    ("Vint Cerf", "23 June 1943", None, "American", "New Haven, Connecticut, USA", "Internet Pioneer", "Technology Pioneers", "Co-designed TCP/IP; known as one of the 'Fathers of the Internet'."),
    ("Larry Page", "26 March 1973", None, "American", "East Lansing, Michigan, USA", "Computer Scientist", "Technology Pioneers", "Co-founder of Google."),
    ("Sergey Brin", "21 August 1973", None, "American", "Moscow, Soviet Union", "Computer Scientist", "Technology Pioneers", "Co-founder of Google."),
    ("Guido van Rossum", "31 January 1956", None, "Dutch", "Haarlem, Netherlands", "Computer Programmer", "Technology Pioneers", "Creator of the Python programming language."),
    ("James Gosling", "19 May 1955", None, "Canadian", "Calgary, Canada", "Computer Scientist", "Technology Pioneers", "Creator of the Java programming language."),
    ("Jensen Huang", "17 February 1963", None, "Taiwanese-American", "Tainan, Taiwan", "Electrical Engineer", "Technology Pioneers", "Co-founder and CEO of NVIDIA."),

    # Historical Personalities (+10 -> 15)
    ("Genghis Khan", "c. 1162", "August 1227", "Mongol", "Delüün Boldog", "Founder of the Mongol Empire", "Historical Personalities", "United nomadic tribes to create the largest contiguous empire in history."),
    ("Queen Elizabeth I", "7 September 1533", "24 March 1603", "English", "Greenwich, England", "Queen of England and Ireland", "Historical Personalities", "Presided over the Elizabethan Era and the English Renaissance."),
    ("Queen Victoria", "24 May 1819", "22 January 1901", "British", "London, England", "Queen of the United Kingdom", "Historical Personalities", "Reigned for 63 years during the Victorian Era."),
    ("Akbar the Great", "15 October 1542", "27 October 1605", "Mughal Indian", "Umerkot", "Mughal Emperor", "Historical Personalities", "Third Mughal Emperor, celebrated for religious tolerance and governance."),
    ("Chhatrapati Shivaji Maharaj", "19 February 1630", "3 April 1680", "Indian", "Shivneri Fort, Maharashtra, India", "Founder of the Maratha Empire", "Historical Personalities", "Celebrated for military strategy, naval power, and progressive administration."),
    ("Maharana Pratap", "9 May 1540", "19 January 1597", "Indian", "Kumbhalgarh, Rajasthan, India", "King of Mewar", "Historical Personalities", "Symbol of Rajput valor and resistance."),
    ("Tipu Sultan", "1 December 1751", "4 May 1799", "Indian", "Devanahalli, Karnataka, India", "Ruler of Mysore", "Historical Personalities", "Known as the 'Tiger of Mysore'; pioneered iron-cased Mysorean rockets."),
    ("Charlemagne", "2 April 748", "28 January 814", "Frankish", "Francia", "Emperor of the Romans", "Historical Personalities", "United much of Western Europe during the Early Middle Ages."),
    ("Joan of Arc", "c. 1412", "30 May 1431", "French", "Domrémy, France", "Military Leader and Saint", "Historical Personalities", "Heroine of France during the Hundred Years' War."),
    ("Tutankhamun", "c. 1341 BCE", "c. 1323 BCE", "Egyptian", "Ancient Egypt", "Pharaoh of Egypt", "Historical Personalities", "Famous 18th Dynasty pharaoh whose intact tomb was discovered in 1922."),

    # Football Legends (+7 -> 15)
    ("Johan Cruyff", "25 April 1947", "24 March 2016", "Dutch", "Amsterdam, Netherlands", "Footballer and Manager", "Football Legends", "3-time Ballon d'Or winner and pioneer of Total Football."),
    ("Ronaldo Nazário", "18 September 1976", None, "Brazilian", "Rio de Janeiro, Brazil", "Footballer", "Football Legends", "2-time FIFA World Cup winner and 2-time Ballon d'Or winner."),
    ("Andrés Iniesta", "11 May 1984", None, "Spanish", "Fuentealbilla, Spain", "Footballer", "Football Legends", "Scored the winning goal in the 2010 FIFA World Cup Final."),
    ("Xavi Hernández", "25 January 1980", None, "Spanish", "Terrassa, Spain", "Footballer and Manager", "Football Legends", "Midfield maestro of FC Barcelona and Spain's 2010 World Cup triumph."),
    ("Franz Beckenbauer", "11 September 1945", "7 January 2024", "German", "Munich, Germany", "Footballer and Manager", "Football Legends", "Won the FIFA World Cup both as player (1974) and manager (1990)."),
    ("Luka Modrić", "9 September 1985", None, "Croatian", "Zadar, Croatia", "Footballer", "Football Legends", "2018 Ballon d'Or winner who led Croatia to the 2018 World Cup Final."),
    ("Thierry Henry", "17 August 1977", None, "French", "Les Ulis, France", "Footballer and Pundit", "Football Legends", "1998 World Cup winner and Arsenal's all-time top goalscorer.")
]


def slugify(name: str) -> str:
    s = name.lower().replace(".", "").replace("'", "").replace("–", "-")
    out = []
    for ch in s:
        if ch.isalnum():
            out.append(ch)
        elif ch in (" ", "-"):
            out.append("-")
    res = "".join(out)
    while "--" in res:
        res = res.replace("--", "-")
    return res.strip("-")


def main():
    people = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    existing_slugs = {p["slug"] for p in people}

    added = 0
    for name, dob, dod, nat, bp, prof, cat, contrib in NEW_ENTRIES:
        if name == "medha-patkar":
            name = "Medha Patkar"
        slug = slugify(name)
        if slug in existing_slugs:
            continue
        existing_slugs.add(slug)
        people.append({
            "slug": slug,
            "name": name,
            "image": f"{slug}.jpg",
            "dob": dob,
            "dod": dod,
            "nationality": nat,
            "birthplace": bp,
            "profession": prof,
            "category": cat,
            "early_life": f"{name} was born in {bp} and rose to prominence through dedication to {prof.lower()}.",
            "education": "Formal and self-directed mastery in their field",
            "career_journey": contrib,
            "major_contributions": contrib,
            "achievements": [contrib],
            "awards": ["Recognized globally for lasting contributions"],
            "quotes": [],
            "interesting_facts": [f"Celebrated as a leading figure in {cat}."],
            "timeline": [{"year": dob.split()[-1] if dob else "Early", "event": f"Born in {bp}"}],
            "featured": False,
            "popular": False,
            "recently_added": True,
        })
        added += 1

    DATA_PATH.write_text(json.dumps(people, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Added {added} personalities. Total: {len(people)}")

    cats = {}
    for p in people:
        cats[p["category"]] = cats.get(p["category"], 0) + 1
    for cat, count in sorted(cats.items()):
        print(f"  - {cat}: {count}")


if __name__ == "__main__":
    main()
