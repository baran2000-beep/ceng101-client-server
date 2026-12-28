# ceng101
Ad Soyad: Yılmaz Baran Ateşeli;
Numaram: 260444033;
Program ilk server sonra client ın başlatılmasıyla çalışır

Sunucu tarafında bind, listen ve accept ne işe yarar?
bind(("localhost", 1313)) sunucu soketini 1313 portuna bağlar
listen() gelen bağlantıyı kabul etmeye hazırlanır, () istemci kuyruğu bekleme süresi
accept() istemci bağlanana kadar bekler; veri alışverişi için yeni soket(client) ve istemcinin adresini alır(client_address)

İstemci sunucu çalışmıyorken bağlanmaya çalışırsa ne olur?
Portunda bakan bir süreç olmadığı için reddedilir

Sunucu bir istemciyle konuşurken ikinci bir istemci bağlanmaya çalışırsa ne olur?
İki accept() beklemediğinden boşta kalır

