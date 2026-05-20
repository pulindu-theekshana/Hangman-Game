hangman_pic = [
    """
     +---+
     |   |
         |
         |
         |
         |
    =========
    """, 
    """
     +---+
     |   |
     O   |
         |
         |
         |
    =========
    """, 
    """
     +---+
     |   |
     O   |
     |   |
         |
         |
    =========
    """, 
    """
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =========
    """, 
    """
     +---+
     |   |
     O   |
    /|\  |
         |
         |
    =========
    """, 
    """
     +---+
     |   |
     O   |
    /|\  |
    /    |
         |
    =========
    """, 
    """
     +---+
     |   |
     O   |
    /|\  |
    / \  |
         |
    =========
    """
]



intro = """ 
 _                                             
| |                                            
| |__   __ _ _ __   __ _ _ __ ___   __ _ _ __  
| '_ \ / _` | '_ \ / _` | '_ ` _ \ / _` | '_ \ 
| | | | (_| | | | | (_| | | | | | | (_| | | | |
|_| |_|\__,_|_| |_|\__, |_| |_| |_|\__,_|_| |_|
                    __/ |                      
                   |___/  """


final_words_list = ["able","about","above","accept","across","act","action","active","add","after",
"again","age","ago","air","all","allow","almost","alone","along","already",
"also","always","among","amount","and","animal","answer","any","appear","apply",
"area","arm","around","art","ask","at","attack","away","baby","back","bad","bag",
"ball","bank","bar","base","basic","bath","be","bear","beat","beauty","because",
"become","bed","before","begin","behind","believe","best","better","between",
"big","bill","bird","bit","black","blood","blue","board","body","book","born",
"both","box","boy","break","bring","brother","build","burn","business","but",
"buy","by","call","camera","can","car","card","care","carry","case","cat",
"catch","cause","cell","center","chair","chance","change","check","child",
"choose","city","class","clean","clear","close","cloth","cloud","coach","cold",
"color","come","common","company","compare","complete","control","cook","copy",
"corn","cost","could","country","course","cover","create","cross","cry","cup",
"cut","dark","data","day","dead","deal","dear","death","decide","deep","degree",
"depend","desk","detail","develop","die","different","dinner","direction","do",
"doctor","dog","door","down","draw","dream","drive","drop","dry","during","each",
"early","east","easy","eat","edge","effect","egg","eight","either","end","enemy",
"energy","engine","enough","enter","equal","even","event","ever","every",
"example","eye","face","fact","fall","family","far","farm","fast","father",
"fear","feel","feet","few","field","fight","fill","film","final","find","fine",
"finger","finish","fire","first","fish","five","floor","fly","follow","food",
"foot","for","force","forest","form","forward","four","free","friend","from",
"front","full","game","garden","gas","general","get","girl","give","glass","go",
"goal","good","great","green","ground","group","grow","guess","gun","hair","half",
"hand","hang","happy","hard","have","head","health","hear","heart","heat",
"heavy","help","her","here","high","him","his","history","hit","hold","home",
"hope","horse","hospital","hot","hour","house","how","human","hundred","husband",
"idea","if","image","important","in","include","increase","interest","into",
"iron","is","issue","it","item","job","join","just","keep","key","kid","kill",
"kind","king","kitchen","know","land","language","large","last","late","laugh",
"law","lead","learn","leave","left","leg","less","let","letter","level","lie",
"life","light","like","line","list","listen","little","live","long","look",
"lose","love","low","machine","main","make","man","many","map","mark","market",
"matter","may","me","mean","measure","meet","member","memory","method","middle",
"might","mile","milk","mind","minute","miss","money","month","more","morning",
"most","mother","move","much","music","must","name","nation","near","need",
"never","new","news","next","night","no","north","note","nothing","notice",
"now","number","object","of","off","offer","office","often","oil","old","on",
"once","one","only","open","order","other","our","out","over","own","page",
"paper","part","party","pass","past","pay","people","per","person","pick",
"picture","piece","place","plan","plant","play","point","police","poor","power",
"price","problem","product","program","project","pull","push","put","quality",
"question","quick","quiet","race","rain","raise","range","rate","reach","read",
"ready","real","reason","receive","record","red","remain","remember","report",
"rest","result","return","rich","ride","right","ring","rise","road","rock",
"room","rule","run","safe","same","save","say","school","science","sea","seat",
"second","section","see","seem","sell","send","sense","serve","set","seven",
"share","she","ship","short","shot","should","show","side","sign","simple",
"since","sing","sister","sit","six","size","sleep","slow","small","smile",
"snow","so","soft","some","song","soon","sound","south","space","speak","speed",
"spend","spring","stand","star","start","state","stay","step","still","stop",
"store","story","street","strong","student","study","such","sudden","summer",
"sun","support","sure","system","table","take","talk","teach","team","tell",
"ten","test","than","thank","that","the","their","them","then","there","these",
"they","thing","think","third","this","those","though","three","through","time",
"to","today","together","tonight","too","top","total","touch","town","trade",
"train","travel","tree","trip","true","try","turn","two","type","under","unit",
"until","up","use","usual","value","very","view","visit","voice","wait","walk",
"wall","want","war","warm","was","watch","water","way","we","wear","week",
"weight","well","west","what","when","where","which","while","white","who",
"whole","why","wide","wife","will","win","wind","window","wish","with","woman",
"word","work","world","worry","write","wrong","year","yes","yet","you","young"
]