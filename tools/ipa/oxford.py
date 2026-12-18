# Oxford Learner's Dictionaries, British English; strong forms of function words. Keys = word with letters only.
SKIP = {'we', 'a', 'to', 'are', 'i', 'my', 'me', 'be', 'so', 'go', 'he', 'no'}
OX = {
 # function words
 'we':'wiː','a':'ə','to':'tuː','are':'ɑː(r)','i':'aɪ','my':'maɪ','me':'miː','be':'biː','so':'səʊ','go':'ɡəʊ','he':'hiː','no':'nəʊ',
 'the':'ðə','of':'ɒv','and':'ænd','for':'fɔː(r)','our':'ˈaʊə(r)','your':'jɔː(r)','you':'juː','at':'æt','in':'ɪn','on':'ɒn',
 'it':'ɪt','is':'ɪz','as':'æz','with':'wɪð','from':'frɒm','this':'ðɪs','thy':'ðaɪ','thee':'ðiː','ye':'jiː','o':'əʊ','oh':'əʊ',
 'us':'ʌs','but':'bʌt','nor':'nɔː(r)','up':'ʌp','whom':'huːm','where':'weə(r)','will':'wɪl','could':'kʊd','all':'ɔːl',
 # Blest Are You, Lord
 'blest':'blest','lord':'lɔːd','god':'ɡɒd','creation':'kriˈeɪʃn','thanks':'θæŋks','goodness':'ˈɡʊdnəs','bread':'bred',
 'offer':'ˈɒfə(r)','fruit':'fruːt','earth':'ɜːθ','work':'wɜːk','hands':'hændz','become':'bɪˈkʌm','life':'laɪf','wine':'waɪn',
 'cup':'kʌp','joy':'dʒɔɪ','blessed':'ˈblesɪd','bless':'bles','forever':'fərˈevə(r)','amen':'ɑːˈmen','men':'men',
 # Immaculate Mother
 'immaculate':'ɪˈmækjələt','mother':'ˈmʌðə(r)','come':'kʌm','call':'kɔːl','low':'ləʊ','altar':'ˈɔːltə(r)','before':'bɪˈfɔː(r)',
 'fall':'fɔːl','ave':'ˈɑːveɪ','grief':'ɡriːf','temptation':'tempˈteɪʃn','pain':'peɪn',"we'll":'wiːl','seek':'siːk','vain':'veɪn',
 'pray':'preɪ','church':'tʃɜːtʃ','upon':'əˈpɒn','sweetest':'ˈswiːtɪst','lady':'ˈleɪdi','land':'lænd','birth':'bɜːθ',
 'maria':'məˈriːə',
 # Take Our Bread
 'take':'teɪk','ask':'ɑːsk','hearts':'hɑːts','love':'lʌv','lives':'laɪvz','father':'ˈfɑːðə(r)','yours':'jɔːz','stand':'stænd',
 'table':'ˈteɪbl','set':'set','eat':'iːt',"can't":'kɑːnt','forget':'fəˈɡet','sign':'saɪn','yet':'jet','holy':'ˈhəʊli',
 'people':'ˈpiːpl','standing':'ˈstændɪŋ','washed':'wɒʃt','blood':'blʌd','spirit':'ˈspɪrɪt','filled':'fɪld','hungry':'ˈhʌŋɡri',
 'await':'əˈweɪt','food':'fuːd','poor':'pɔː(r)',"we've":'wiːv','brought':'brɔːt','ourselves':'ˌaʊəˈselvz','best':'best',
 # Lift Up Your Head
 'lift':'lɪft','heads':'hedz','mighty':'ˈmaɪti','gates':'ɡeɪts','behold':'bɪˈhəʊld','king':'kɪŋ','glory':'ˈɡlɔːri','waits':'weɪts',
 'city':'ˈsɪti','christ':'kraɪst','ruler':'ˈruːlə(r)','confest':'kənˈfest','fling':'flɪŋ','wide':'waɪd','portals':'ˈpɔːtlz',
 'heart':'hɑːt','make':'meɪk','temple':'ˈtempl','apart':'əˈpɑːt',"sov'reign":'ˈsɒvrɪn','enter':'ˈentə(r)','let':'let','new':'njuː',
 'nobler':'ˈnəʊblə(r)','begin':'bɪˈɡɪn','kings':'kɪŋz','drawing':'ˈdrɔːɪŋ','near':'nɪə(r)','savior':'ˈseɪvjə(r)','world':'wɜːld',
 'here':'hɪə(r)','happy':'ˈhæpi','homes':'həʊmz','triumph':'ˈtraɪʌmf','comes':'kʌmz','earthly':'ˈɜːθli','use':'juːs',
 "heav'n's":'hevnz','employ':'ɪmˈplɔɪ','adorned':'əˈdɔːnd','prayer':'preə(r)','guide':'ɡaɪd','until':'ənˈtɪl',
 'glorious':'ˈɡlɔːriəs','crown':'kraʊn','won':'wʌn',
 # Waiting in Silence
 'waiting':'ˈweɪtɪŋ','silence':'ˈsaɪləns','hope':'həʊp','long':'lɒŋ','trust':'trʌst','truth':'truːθ','thirst':'θɜːst',
 'ever':'ˈevə(r)','emmanuel':'ɪˈmænjuəl','jesus':'ˈdʒiːzəs','sun':'sʌn','justice':'ˈdʒʌstɪs','true':'truː','prince':'prɪns',
 'peace':'piːs','wisdom':'ˈwɪzdəm','incarnate':'ɪnˈkɑːnət','teach':'tiːtʃ','way':'weɪ','show':'ʃəʊ','path':'pɑːθ',
 'maranatha':'ˌmærəˈnɑːθə','key':'kiː','david':'ˈdeɪvɪd','open':'ˈəʊpən','give':'ɡɪv','vision':'ˈvɪʒn','flower':'ˈflaʊə(r)',
 'jesse':'ˈdʒesi','bloom':'bluːm','midst':'mɪdst','garden':'ˈɡɑːdn',
 # Hail, Holy Queen
 'hail':'heɪl','queen':'kwiːn','enthroned':'ɪnˈθrəʊnd','above':'əˈbʌv','mercy':'ˈmɜːsi','sweetness':'ˈswiːtnəs',
 'below':'bɪˈləʊ','sorrow':'ˈsɒrəʊ','when':'wen','breath':'breθ','leaves':'liːvz','son':'sʌn','sing':'sɪŋ',
 'cherubim':'ˈtʃerəbɪm','seraphim':'ˈserəfɪm','woe':'wəʊ',"heav'n":'hevn','resound':'rɪˈzaʊnd','hymn':'hɪm',
 'salve':'ˈsɑːlveɪ','regina':'reɪˈdʒiːnə',
 # All the Ends of the Earth
 'ends':'endz','creatures':'ˈkriːtʃəz','sea':'siː','eyes':'aɪz','wonders':'ˈwʌndəz','master':'ˈmɑːstə(r)','has':'hæz',
 'world':'wɜːld','break':'breɪk','into':'ˈɪntuː','song':'sɒŋ','deeds':'diːdz','done':'dʌn',"ev'ry":'ˈevri','age':'eɪdʒ',
 'heaven':'ˈhevn','shall':'ʃæl','re':'rɪ','joice':'dʒɔɪs','his':'hɪz','might':'maɪt','nation':'ˈneɪʃn','him':'hɪm',
 'made':'meɪd','salvation':'sælˈveɪʃn','known':'nəʊn','faithful':'ˈfeɪθfl','prom':'ˈprɒm','ises':'ɪsɪz','old':'əʊld',
 'holds':'həʊldz','music':'ˈmjuːzɪk',
 # Maranatha (2)
 'coming':'ˈkʌmɪŋ','image':'ˈɪmɪdʒ','have':'hæv','fashioned':'ˈfæʃnd','weakness':'ˈwiːknəs','turned':'tɜːnd',
 'darkness':'ˈdɑːknəs','sent':'sent',"ev'ryone":'ˈevriwʌn','day':'deɪ','return':'rɪˈtɜːn','given':'ˈɡɪvn','voice':'vɔɪs',
 'praise':'preɪz','name':'neɪm','longing':'ˈlɒŋɪŋ','light':'laɪt','word':'wɜːd','compassion':'kəmˈpæʃn',
 'humankind':'ˌhjuːmənˈkaɪnd',"god's":'ɡɒdz','gentle':'ˈdʒentl','just':'dʒʌst','deliverer':'dɪˈlɪvərə(r)','bring':'brɪŋ',
 'home':'həʊm',
 # O Come, O Come, Emmanuel
 'ransom':'ˈrænsəm','captive':'ˈkæptɪv','thou':'ðaʊ','high':'haɪ','order':'ˈɔːdə(r)','things':'θɪŋz','who':'huː',
 'tribes':'traɪbz','by':'baɪ','rod':'rɒd',"jesse's":'ˈdʒesiz','stem':'stem','foe':'fəʊ','de':'dɪ','dayspring':'ˈdeɪsprɪŋ',
 'cheer':'tʃɪə(r)','desire':'dɪˈzaɪə(r)','nations':'ˈneɪʃnz','bind':'baɪnd','one':'wʌn','israel':'ˈɪzreɪl','that':'ðæt',
 'mourns':'mɔːnz','lonely':'ˈləʊnli','exile':'ˈeksaɪl','un':'ʌn','far':'fɑː(r)','nigh':'naɪ','knowledge':'ˈnɒlɪdʒ',
 "sinai's":'ˈsaɪnaɪz','height':'haɪt','ancient':'ˈeɪnʃənt','times':'taɪmz','did':'dɪd','law':'lɔː','liver':'ˈlɪvə(r)',
 'them':'ðem','power':'ˈpaʊə(r)','save':'seɪv',"heav'nly":'ˈhevnli','safe':'seɪf','leads':'liːdz','disperse':'dɪˈspɜːs',
 'gloomy':'ˈɡluːmi','clouds':'klaʊdz','night':'naɪt','bid':'bɪd','strife':'straɪf','quarrel':'ˈkwɒrəl','cease':'siːs',
 'til':'tɪl','appear':'əˈpɪə(r)','rejoice':'rɪˈdʒɔɪs','her':'hɜː(r)','ways':'weɪz','cloud':'klaʊd','majesty':'ˈmædʒəsti',
 'awe':'ɔː',"vict'ry":'ˈvɪktri',"o'er":'ɔː(r)','grave':'ɡreɪv','more':'mɔː(r)','cause':'kɔːz','sigh':'saɪ',"death's":'deθs',
 'dark':'dɑːk','shadow':'ˈʃædəʊ','put':'pʊt','flight':'flaɪt','fill':'fɪl',"heaven's":'ˈhevnz',
 # Lord, Emmanuel, Come
 'bright':'braɪt','clear':'klɪə(r)','trumpet':'ˈtrʌmpɪt','blast':'blɑːst','herald':'ˈherəld','shout':'ʃaʊt','goes':'ɡəʊz',
 'out':'aʊt','drive':'draɪv','through':'θruː','lofty':'ˈlɒfti','place':'pleɪs','messenger':'ˈmesɪndʒə(r)','see':'siː',
 "pow'r":'ˈpaʊə(r)','wilderness':'ˈwɪldənəs','highway':'ˈhaɪweɪ','hills':'hɪlz','mountains':'ˈmaʊntənz','laid':'leɪd',
 'cast':'kɑːst','fear':'fɪə(r)','aside':'əˈsaɪd','say':'seɪ','jerusalem':'dʒəˈruːsələm','victories':'ˈvɪktəriz',
 'shepherdlike':'ˈʃepədlaɪk','feed':'fiːd','flock':'flɒk','valley':'ˈvæli','lifted':'ˈlɪftɪd','look':'lʊk',
 'around':'əˈraʊnd','hour':'ˈaʊə(r)','arms':'ɑːmz','leading':'ˈliːdɪŋ','rest':'rest','listen':'ˈlɪsn',
 "creation's":'kriˈeɪʃnz','cry':'kraɪ','answer':'ˈɑːnsə(r)',"nature's":'ˈneɪtʃəz','deepest':'ˈdiːpɪst',
 'yearning':'ˈjɜːnɪŋ','manifest':'ˈmænɪfest','reign':'reɪn','shining':'ˈʃaɪnɪŋ','star':'stɑː(r)','morning':'ˈmɔːnɪŋ',
 'rise':'raɪz','scatter':'ˈskætə(r)','shade':'ʃeɪd','eternal':'ɪˈtɜːnl',
}
# O Come, All Ye Faithful / What Child Is This? / Joy to the World (26 Dec 2026)
OX.update({
 'adore':'əˈdɔː(r)','dore':'ˈdɔː(r)','angels':'ˈeɪndʒlz','bethlehem':'ˈbeθlɪhem','born':'bɔːn','choirs':'ˈkwaɪəz',
 'citizens':'ˈsɪtɪznz','exultation':'ˌeɡzʌlˈteɪʃn','flesh':'fleʃ',"giv'n":'ɡɪvn','greet':'ɡriːt','highest':'ˈhaɪɪst',
 'joyful':'ˈdʒɔɪfl','now':'naʊ','triumphant':'traɪˈʌmfənt','yea':'jeɪ','ap':'ə','pearing':'ˈpɪərɪŋ',
 'anthems':'ˈænθəmz','ass':'æs','babe':'beɪb','brings':'brɪŋz','child':'tʃaɪld','christian':'ˈkrɪstʃən','enthrone':'ɪnˈθrəʊn',
 'estate':'ɪˈsteɪt','feeding':'ˈfiːdɪŋ','gold':'ɡəʊld','good':'ɡʊd','guard':'ɡɑːd','haste':'heɪst','incense':'ˈɪnsens',
 'keeping':'ˈkiːpɪŋ','lap':'læp','laud':'lɔːd','lies':'laɪz','loving':'ˈlʌvɪŋ','mary':'ˈmeəri',"mary's":'ˈmeəriz','mean':'miːn',
 'myrrh':'mɜː(r)','own':'əʊn','ox':'ɒks','peasant':'ˈpeznt','pleading':'ˈpliːdɪŋ','shepherds':'ˈʃepədz','silent':'ˈsaɪlənt',
 'sinners':'ˈsɪnəz','sleeping':'ˈsliːpɪŋ','such':'sʌtʃ','sweet':'swiːt','watch':'wɒtʃ','what':'wɒt','while':'waɪl','why':'waɪ',
 'fields':'fiːldz','floods':'flʌdz','glories':'ˈɡlɔːriz','grace':'ɡreɪs','makes':'meɪks','nature':'ˈneɪtʃə(r)','peat':'ˈpiːt',
 'plains':'pleɪnz','prepare':'prɪˈpeə(r)','prove':'pruːv','receive':'rɪˈsiːv','reigns':'reɪnz','repeat':'rɪˈpiːt',
 'righteousness':'ˈraɪtʃəsnəs','rocks':'rɒks','room':'ruːm','rules':'ruːlz','songs':'sɒŋz','sounding':'ˈsaʊndɪŋ',
})
# Angels We Have Heard on High / Go and Tell Everyone (2 Jan 2027); Latin refrain = Church Latin
OX.update({
 'bended':'ˈbendɪd','echoing':'ˈekəʊɪŋ','heard':'hɜːd','inspire':'ɪnˈspaɪə(r)','joyous':'ˈdʒɔɪəs','jubilee':'ˈdʒuːbɪliː',
 'knee':'niː','may':'meɪ','newborn':'ˈnjuːbɔːn','prolong':'prəˈlɒŋ','reply':'rɪˈplaɪ','singing':'ˈsɪŋɪŋ','strains':'streɪnz',
 'sweetly':'ˈswiːtli','their':'ðeə(r)','tidings':'ˈtaɪdɪŋz','which':'wɪtʃ','whose':'huːz',
 'gloria':'ˈɡlɔria','excelsis':'ekˈʃelsis','deo':'ˈdeo',
 'blind':'blaɪnd','called':'kɔːld','can':'kæn','do':'duː','downtrodden':'ˈdaʊntrɒdn','every':'ˈevri','everyone':'ˈevriwʌn',
 'free':'friː',"i'm":'aɪm','kingdom':'ˈkɪŋdəm','news':'njuːz','part':'ˈpɑːt',"pris'ners":'ˈprɪznəz','sending':'ˈsendɪŋ',
 'tell':'tel','they':'ðeɪ','throughout':'θruːˈaʊt','whole':'həʊl','witnesses':'ˈwɪtnəsɪz',
})
# We Three Kings / Hark! the Herald Angels Sing (9 Jan 2027)
OX.update({
 'afar':'əˈfɑː(r)','again':'əˈɡen','arise':'əˈraɪz','bearing':'ˈbeərɪŋ','beauty':'ˈbjuːti',"bethlehem's":'ˈbeθlɪhemz',
 'bitter':'ˈbɪtə(r)','bleeding':'ˈbliːdɪŋ','breathes':'briːðz','ceasing':'ˈsiːsɪŋ','deity':'ˈdeɪəti','dying':'ˈdaɪɪŋ',
 'field':'fiːld','following':'ˈfɒləʊɪŋ','fountain':'ˈfaʊntən','frankincense':'ˈfræŋkɪnsens','gathering':'ˈɡæðərɪŋ',
 'gifts':'ɡɪfts','gloom':'ɡluːm','halleluiah':'ˌhælɪˈluːjə','its':'ɪts','mine':'maɪn','moor':'mɔː(r)','most':'məʊst',
 'mountain':'ˈmaʊntən','never':'ˈnevə(r)','orient':'ˈɔːriənt','over':'ˈəʊvə(r)','owns':'əʊnz','perfect':'ˈpɜːfɪkt',
 'perfume':'ˈpɜːfjuːm','plain':'pleɪn','praising':'ˈpreɪzɪŋ',"pray'r":'preə(r)','proceeding':'prəˈsiːdɪŋ',
 'raising':'ˈreɪzɪŋ','replies':'rɪˈplaɪz','royal':'ˈrɔɪəl','sacrifice':'ˈsækrɪfaɪs',"seal'd":'siːld','sighing':'ˈsaɪɪŋ',
 'sorrowing':'ˈsɒrəʊɪŋ','stars':'stɑːz','still':'stɪl','stonecold':'ˌstəʊn ˈkəʊld','three':'θriː','tomb':'tuːm',
 'traverse':'trəˈvɜːs','westward':'ˈwestwəd','wonder':'ˈwʌndə(r)','worship':'ˈwɜːʃɪp','yonder':'ˈjɒndə(r)',
 'adored':'əˈdɔːd','angelic':'ænˈdʒelɪk','die':'daɪ','dwell':'dwel','everlasting':'ˌevəˈlɑːstɪŋ','godhead':'ˈɡɒdhed',
 'hark':'hɑːk','healing':'ˈhiːlɪŋ',"heav'nborn":'ˈhevnbɔːn','hold':'ˈhəʊld','hosts':'həʊsts','join':'dʒɔɪn','late':'leɪt',
 'lays':'leɪz','man':'mæn','mild':'maɪld','offspring':'ˈɒfsprɪŋ','pleased':'pliːzd','proclaim':'prəˈkleɪm','raise':'reɪz',
 'reconciled':'ˈrekənsaɪld',"ris'n":'ˈrɪzn','second':'ˈsekənd','skies':'skaɪz',"th'incarnate":'ðɪnˈkɑːnət','time':'taɪm',
 'veiled':'veɪld',"virgin's":'ˈvɜːdʒɪnz','wings':'wɪŋz','womb':'wuːm',
})
# Blest Be the Lord (30 Jan 2027)
OX.update({
 'alone':'əˈləʊn','although':'ɔːlˈðəʊ','armor':'ˈɑːmə(r)','arrow':'ˈærəʊ','battle':'ˈbætl','beneath':'bɪˈniːθ','down':'daʊn',
 'dwelling':'ˈdwelɪŋ','evil':'ˈiːvl','fallen':'ˈfɔːlən','find':'faɪnd','flies':'flaɪz','foes':'fəʊz','hand':'hænd','harm':'hɑːm',
 "i'll":'aɪl','need':'niːd','nets':'nets','not':'nɒt','protect':'prəˈtekt','release':'rɪˈliːs','saves':'seɪvz','secure':'sɪˈkjʊə(r)',
 'settle':'ˈsetl','shaken':'ˈʃeɪkən','shrink':'ʃrɪŋk','side':'saɪd','soul':'səʊl','strike':'straɪk','strong':'strɒŋ',
 'terrors':'ˈterəz','thousand':'ˈθaʊznd','wage':'weɪdʒ','wicked':'ˈwɪkɪd',
})
# In Bethlehem / Be Not Afraid (9 & 30 Jan 2027)
OX.update({
 "angel's":'ˈeɪndʒlz',"baby's":'ˈbeɪbiz','breathing':'ˈbriːðɪŋ','crib':'krɪb','donkey':'ˈdɒŋki','face':'feɪs','felt':'felt',
 'gives':'ɡɪvz','humbly':'ˈhʌmbli',"jesus'":'ˈdʒiːzəsɪz','kept':'kept','kneel':'niːl','knelt':'nelt','labor':'ˈleɪbə(r)',
 'lead':'liːd','lowly':'ˈləʊli','manger':'ˈmeɪndʒə(r)','rang':'ræŋ','real':'rɪəl','shines':'ʃaɪnz','shone':'ʃɒn','slept':'slept',
 'throne':'θrəʊn','warmed':'wɔːmd','wise':'waɪz',
 'afraid':'əˈfreɪd','always':'ˈɔːlweɪz','am':'æm','amid':'əˈmɪd','barren':'ˈbærən','because':'bɪˈkɒz','burning':'ˈbɜːnɪŋ',
 'cross':'krɒs','death':'deθ','desert':'ˈdezət','drown':'draʊn','flames':'fleɪmz','follow':'ˈfɒləʊ','foreign':'ˈfɒrən',
 'harmed':'hɑːmd','hate':'heɪt','hell':'hel','if':'ɪf','insult':'ɪnˈsʌlt','know':'nəʊ','lands':'lændz','laugh':'lɑːf','live':'lɪv',
 'mourn':'mɔːn','pass':'pɑːs','raging':'ˈreɪdʒɪŋ','safety':'ˈseɪfti','speak':'spiːk','theirs':'ðeəz','though':'ðəʊ',
 'tongues':'tʌŋz','understand':'ˌʌndəˈstænd','walk':'wɔːk','wander':'ˈwɒndə(r)','waters':'ˈwɔːtəz','weep':'wiːp','words':'wɜːdz',
})
# Away in a Manger (9 Jan 2027)
OX.update({
 'asleep':'əˈsliːp','awakes':'əˈweɪks','away':'əˈweɪ','baby':'ˈbeɪbi','bed':'bed','care':'keə(r)','cattle':'ˈkætl',
 'children':'ˈtʃɪldrən','close':'kləʊs','cradle':'ˈkreɪdl','crying':'ˈkraɪɪŋ','dear':'dɪə(r)','fit':'fɪt','hay':'heɪ','head':'hed',
 'lay':'leɪ','little':'ˈlɪtl','looked':'lʊkt','lowing':'ˈləʊɪŋ','sky':'skaɪ','stay':'steɪ','tender':'ˈtendə(r)','there':'ðeə(r)','till':'tɪl',
})
# Bind Us Together (23 Jan 2027)
OX.update({
 'body':'ˈbɒdi','branches':'ˈbrɑːntʃɪz','broken':'ˈbrəʊkən','cannot':'ˈkænɒt','cords':'kɔːdz','host':'həʊst','invites':'ɪnˈvaɪts',
 'many':'ˈmeni','only':'ˈəʊnli','together':'təˈɡeðə(r)','vine':'vaɪn',
})
