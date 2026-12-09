# Guides pratiques ajoutés le 8 décembre 2026 : entreprises (ARC, Revenu Québec, CNESST, Registraire), paiements et dépôt direct.
APPURL = 'https://app.boujradcpa.com'
CA = 'https://www.canada.ca/fr/agence-revenu'
RQ = 'https://www.revenuquebec.ca/fr'

GUIDES2 = [
 dict(slug='mon-dossier-entreprise-arc', cat='Gouvernement du Canada', titre='Mon dossier d’entreprise de l’ARC : obtenir l’accès',
  resume='Ajouter votre numéro d’entreprise à votre compte de l’ARC pour voir vos comptes d’impôt, de retenues sur la paie et votre courrier.',
  corps=f'''
<p class="lede">Mon dossier d’entreprise est la partie « entreprise » de votre compte de l’ARC. Vous y voyez les soldes et les avis de votre société (impôt des sociétés, retenues sur la paie), vous y recevez le courrier de l’ARC et vous pouvez y autoriser votre comptable.</p>
<div class="need"><strong>À avoir sous la main</strong><ul><li>Votre propre accès à votre compte de l’ARC (le même que pour Mon dossier). Pas encore inscrit? Voyez <a href="compte-arc.html">Créer votre compte de l’ARC</a>.</li><li>Le numéro d’entreprise (NE) de la société, 9 chiffres, inscrit sur les avis de l’ARC et sur le certificat de constitution</li><li>Être propriétaire, administrateur ou dirigeant de l’entreprise</li></ul></div>
<h2>Les étapes</h2><ol class="gsteps">
<li><b>Connectez-vous à votre compte de l’ARC</b><p>Avec votre partenaire de connexion (votre banque) ou votre ID utilisateur de l’ARC. Un code d’accès à usage unique vous est demandé à chaque connexion.</p></li>
<li><b>Sur la page d’accueil, choisissez « Ajouter un compte »</b><p>Puis <em>Compte d’entreprise</em>, et entrez le numéro d’entreprise de la société.</p></li>
<li><b>Confirmez votre lien avec l’entreprise</b><p>L’ARC vérifie que vous êtes propriétaire ou dirigeant. Selon le cas, l’accès est immédiat, ou un code d’accès d’entreprise est envoyé par la poste à l’adresse de la société : entrez-le à votre prochaine connexion.</p></li>
<li><b>Ouvrez le panneau de l’entreprise</b><p>De retour à l’accueil, choisissez votre compte <em>Entreprise</em> : c’est Mon dossier d’entreprise.</p></li>
<li><b>Activez le courrier en ligne</b><p>Ajoutez une adresse courriel pour être avisé des nouveaux avis. Tout le courrier de l’ARC sera ensuite disponible dans le compte.</p></li>
</ol>
<div class="tip"><strong>Au Québec, la TPS est gérée par Revenu Québec.</strong> Vous ne verrez pas votre compte de TPS (RT) dans Mon dossier d’entreprise : vos déclarations de TPS et de TVQ se font dans <a href="mon-dossier-entreprises-revenu-quebec.html">Mon dossier pour les entreprises de Revenu Québec</a>.</div>
<h2>Vous n’avez pas encore de numéro d’entreprise?</h2>
<p>Une société constituée au Québec reçoit son NE automatiquement avec sa constitution. Pour une entreprise individuelle, nous pouvons faire l’inscription pour vous; vous pouvez aussi, dans votre compte de l’ARC, choisir <em>Ajouter un compte</em>, puis <em>Inscrire une entreprise</em>. Le nouveau NE ne s’affiche pas tout seul : ajoutez-le ensuite à votre compte comme ci-dessus.</p>
<h2>Nous donner accès</h2>
<p>Une fois dans Mon dossier d’entreprise, autorisez Boujrad CPA Inc. au niveau 2, pour tout le numéro d’entreprise, sans date de fin. Les étapes sont dans <a href="autoriser-representant.html">Autoriser Boujrad CPA comme représentant</a>.</p>
<div class="src"><strong>Sources officielles</strong> · <a href="{CA}/services/services-electroniques/services-numeriques-entreprises/dossier-entreprise/a-propos-dossier-entreprise.html" rel="noopener">À propos de Mon dossier d’entreprise</a> · <a href="{CA}/services/services-electroniques/services-ouverture-session-arc/aide/page-accueil.html" rel="noopener">Page d’accueil du compte de l’ARC</a></div>'''),

 dict(slug='mon-dossier-entreprises-revenu-quebec', cat='Gouvernement du Québec', titre='Mon dossier pour les entreprises (Revenu Québec) et clicSÉQUR',
  resume='Inscrire votre entreprise à clicSÉQUR – Entreprises pour produire vos déclarations de TPS, de TVQ et de retenues, et voir vos soldes en ligne.',
  corps=f'''
<p class="lede">Mon dossier pour les entreprises est l’espace en ligne de Revenu Québec pour votre entreprise : TPS et TVQ, retenues à la source, impôt des sociétés, attestation de Revenu Québec, courrier. On y entre avec un compte <em>clicSÉQUR – Entreprises</em>, le même qui sert à la CNESST et au Registraire des entreprises.</p>
<div class="need"><strong>À avoir sous la main</strong><ul><li>Le numéro d’entreprise du Québec (NEQ) et votre numéro d’identification de Revenu Québec, s’il vous a été attribué</li><li>Des renseignements tirés d’une déclaration ou d’un avis récent de l’entreprise (Revenu Québec vous les demande pour confirmer l’identité de l’entreprise)</li><li>Le nom de la personne qui sera <em>responsable des services électroniques</em> (RSE) : en général, vous</li></ul></div>
<h2>Les étapes</h2><ol class="gsteps">
<li><b>Allez sur le site de Revenu Québec</b><p>Cliquez sur <em>Mon dossier</em>, puis sur <em>Accéder</em> sous <em>Entreprises</em>. Choisissez l’inscription à clicSÉQUR – Entreprises.</p></li>
<li><b>Inscrivez l’entreprise</b><p>Entrez le NEQ et les renseignements demandés, puis désignez le responsable des services électroniques. Le RSE agit au nom de l’entreprise en ligne : choisissez une personne de confiance.</p></li>
<li><b>Notez votre code d’utilisateur et créez votre mot de passe</b><p>Le code d’utilisateur est attribué à l’inscription. Gardez-le en lieu sûr : il sert aussi à MonEspace CNESST et à Mon bureau du Registraire.</p></li>
<li><b>Attendez la lettre de confirmation</b><p>Revenu Québec envoie toujours une lettre à l’entreprise pour confirmer l’inscription. Certains services ne sont actifs qu’après sa réception.</p></li>
<li><b>Accédez à Mon dossier</b><p>Connectez-vous avec votre code d’utilisateur et votre mot de passe. Vous y verrez les fichiers de l’entreprise (TPS, TVQ, retenues, impôt) et leurs soldes.</p></li>
</ol>
<div class="tip"><strong>Vous avez déjà un compte clicSÉQUR – Entreprises?</strong> Inutile d’inscrire l’entreprise de nouveau : connectez-vous simplement. Si vous avez oublié votre code d’utilisateur, le RSE peut le récupérer en ligne.</div>
<h2>Nous donner accès</h2>
<p>Pour Revenu Québec, c’est nous qui préparons la procuration (formulaire MR-69) : vous la signez en quelques secondes dans votre <a href="{APPURL}/portail.html">portail client</a>. Vous pouvez aussi nous accorder la procuration vous-même dans Mon dossier. Les détails sont dans <a href="autoriser-representant.html">Autoriser Boujrad CPA comme représentant</a>.</p>
<div class="src"><strong>Sources officielles</strong> · <a href="{RQ}/entreprises/mon-dossier/" rel="noopener">Mon dossier pour les entreprises</a> · <a href="{RQ}/definitions/responsable-des-services-electroniques" rel="noopener">Responsable des services électroniques</a> · Aide à la tâche COM-31 (inscription à clicSÉQUR – Entreprises) et COM-32 (accéder à Mon dossier)</div>'''),

 dict(slug='payer-arc-revenu-quebec', cat='Gouvernement du Canada et du Québec', titre='Payer l’ARC et Revenu Québec',
  resume='Payer un solde d’impôt, un acompte, vos taxes ou vos retenues à la source, en ligne et sans erreur de compte.',
  corps=f'''
<p class="lede">La façon la plus simple de payer est votre banque en ligne : vous ajoutez l’ARC ou Revenu Québec comme fournisseur, avec le bon numéro de compte. Le piège le plus fréquent : choisir le mauvais fournisseur, et le paiement arrive dans le mauvais compte.</p>
<h2>Payer l’ARC (impôt fédéral, retenues sur la paie)</h2><ol class="gsteps">
<li><b>Dans votre banque en ligne, ajoutez un fournisseur</b><p>Cherchez « fédéral » ou « ARC » et choisissez le bon : impôt des particuliers (T1), acomptes provisionnels des particuliers, impôt des sociétés, ou retenues sur la paie.</p></li>
<li><b>Entrez le bon numéro de compte</b><p>Particulier : votre NAS. Société : le numéro d’entreprise avec le suffixe du compte (RC0001 pour l’impôt, RP0001 pour la paie). Le numéro exact est sur l’avis ou dans votre portail client.</p></li>
<li><b>Payez quelques jours avant l’échéance</b><p>Le paiement est réputé reçu à la date où l’ARC le reçoit, pas à la date où vous cliquez.</p></li>
</ol>
<p>Autres façons : <em>Mon paiement</em> de l’ARC (carte de débit), le débit préautorisé dans Mon dossier, ou un code QR à un comptoir de Postes Canada.</p>
<h2>Payer Revenu Québec (impôt du Québec, TPS et TVQ, retenues)</h2><ol class="gsteps">
<li><b>Ajoutez le bon fournisseur Revenu Québec</b><p>Dans votre banque en ligne (souvent dans la section <em>Remises gouvernementales</em>) : il y en a plusieurs selon le paiement, par exemple impôt des particuliers, acomptes provisionnels, TPS-TVQ, retenues à la source.</p></li>
<li><b>Utilisez le code ou le numéro de paiement fourni</b><p>Pour un avis ou une déclaration déjà produite, Revenu Québec fournit un <em>code de paiement</em> (fournisseur « Revenu Québec – Code de paiement ») ou un numéro de référence. Il figure sur le bordereau ou dans votre portail client, avec le montant et la date limite.</p></li>
<li><b>Payez avant la date limite</b><p>Les retenues à la source se paient au plus tard le 15 du mois suivant pour la plupart des employeurs.</p></li>
</ol>
<div class="tip"><strong>Au Québec, la TPS se paie à Revenu Québec,</strong> avec la TVQ, dans le même paiement. Ne payez pas votre TPS à l’ARC.</div>
<h2>Après le paiement</h2>
<p>Dans votre portail client, cliquez sur <em>J’ai fait le paiement</em> à côté du montant : nous le notons à votre dossier. Gardez la confirmation de votre banque.</p>
<div class="src"><strong>Sources officielles</strong> · <a href="{CA}/services/paiements-arc.html" rel="noopener">Payer l’ARC</a> · <a href="{RQ}/modes-de-paiement/" rel="noopener">Modes de paiement de Revenu Québec</a></div>'''),

 dict(slug='depot-direct', cat='Gouvernement du Canada et du Québec', titre='Recevoir vos remboursements par dépôt direct',
  resume='Inscrire votre compte bancaire à l’ARC et à Revenu Québec pour recevoir remboursements et prestations plus vite.',
  corps=f'''
<p class="lede">Avec le dépôt direct, vos remboursements d’impôt et vos prestations (allocations pour enfants, crédit pour la TPS, crédit d’impôt pour solidarité) arrivent directement dans votre compte, souvent des semaines plus tôt qu’un chèque. Il faut s’inscrire séparément aux deux gouvernements.</p>
<div class="need"><strong>À avoir sous la main</strong><ul><li>Un spécimen de chèque ou les numéros de votre compte : institution (3 chiffres), succursale ou transit (5 chiffres) et compte</li></ul></div>
<h2>ARC</h2><ol class="gsteps">
<li><b>Le plus simple : par votre banque</b><p>La plupart des banques canadiennes permettent de s’inscrire au dépôt direct de l’ARC dans leur site ou leur application (cherchez « dépôt direct ARC »).</p></li>
<li><b>Ou dans Mon dossier</b><p>Dans votre compte de l’ARC, choisissez votre compte Particulier, puis <em>Profil</em>, faites défiler jusqu’à <em>Dépôt direct</em> et choisissez <em>Modifier</em>. Pour une entreprise, la même section existe dans Mon dossier d’entreprise. L’inscription par téléphone n’est plus offerte.</p></li>
</ol>
<h2>Revenu Québec</h2><ol class="gsteps">
<li><b>Connectez-vous à Mon dossier pour les citoyens</b><p>Voyez <a href="mon-dossier-revenu-quebec.html">Accéder à Mon dossier de Revenu Québec</a>.</p></li>
<li><b>Inscrivez-vous au dépôt direct</b><p>Dans le menu de votre profil, choisissez <em>S’inscrire au dépôt direct</em> et entrez vos numéros de compte. Vous pouvez aussi le faire par votre banque en ligne, si elle offre le service.</p></li>
</ol>
<div class="tip"><strong>Vous changez de banque?</strong> Mettez à jour le dépôt direct avant de fermer l’ancien compte, aux deux gouvernements.</div>
<div class="src"><strong>Sources officielles</strong> · <a href="{CA}/services/a-propos-agence-revenu-canada-arc/depot-direct/particuliers.html" rel="noopener">Dépôt direct de l’ARC</a> · <a href="{RQ}/citoyens/declaration-de-revenus/payer-ou-etre-rembourse/remboursement/remboursement-par-depot-direct/" rel="noopener">Dépôt direct de Revenu Québec</a></div>'''),

 dict(slug='cnesst-employeur', cat='Employeurs', titre='CNESST : votre dossier d’employeur et la déclaration des salaires',
  resume='S’inscrire comme employeur, payer la prime et produire la déclaration des salaires avant le 15 mars.',
  corps=f'''
<p class="lede">Dès que vous avez un employé, même à temps partiel, vous devez être inscrit à la CNESST. La prime d’assurance se paie tout au long de l’année avec vos retenues à la source à Revenu Québec, et une <em>Déclaration des salaires</em> se produit chaque année, avant le 15 mars.</p>
<h2>Vos trois obligations</h2><ol class="gsteps">
<li><b>S’inscrire à la CNESST</b><p>Au moment d’embaucher votre premier employé. Nous pouvons faire l’inscription pour vous : la CNESST vous attribue ensuite un numéro de dossier et un taux de prime selon votre secteur d’activité.</p></li>
<li><b>Payer la prime par versements périodiques</b><p>La prime de la CNESST est versée à Revenu Québec, en même temps que vos retenues à la source, selon la même fréquence. Notre traitement de la paie l’inclut.</p></li>
<li><b>Produire la Déclaration des salaires</b><p>Chaque année avant le 15 mars, vous déclarez les salaires assurables de l’année précédente. La CNESST calcule alors la prime réelle et la compare à vos versements. Une déclaration en retard entraîne une pénalité et des intérêts.</p></li>
</ol>
<h2>Accéder à MonEspace CNESST</h2><ol class="gsteps">
<li><b>Ayez un compte clicSÉQUR – Entreprises</b><p>Le même que pour Revenu Québec : voyez <a href="mon-dossier-entreprises-revenu-quebec.html">Mon dossier pour les entreprises et clicSÉQUR</a>.</p></li>
<li><b>Inscrivez-vous au service de la CNESST</b><p>Dans clicSÉQUR, choisissez le service « CNESST – Normes du travail/Santé et sécurité du travail ».</p></li>
<li><b>Déléguez la déclaration à votre comptable</b><p>MonEspace CNESST permet de déléguer la production de la Déclaration des salaires à une personne externe : autorisez Boujrad CPA Inc. et nous la produirons pour vous.</p></li>
</ol>
<div class="tip"><strong>Votre dernier employé est parti?</strong> La Déclaration des salaires doit alors être transmise au plus tard le 45<sup>e</sup> jour qui suit son départ. Prévenez-nous.</div>
<div class="src"><strong>Sources officielles</strong> · <a href="https://www.cnesst.gouv.qc.ca/fr/droits-obligations-employeurs" rel="noopener">Droits et obligations des employeurs</a> · <a href="https://www.cnesst.gouv.qc.ca/fr/mon-espace-cnesst/mon-espace-cnesst-employeurs" rel="noopener">MonEspace CNESST pour les employeurs</a></div>'''),

 dict(slug='mise-a-jour-registraire', cat='Gouvernement du Québec', titre='La mise à jour annuelle au Registraire des entreprises',
  resume='Garder à jour le registre de votre entreprise (adresse, administrateurs, actionnaires) et éviter la pénalité de retard.',
  corps=f'''
<p class="lede">Toute entreprise immatriculée au Québec doit produire une déclaration de mise à jour annuelle au Registraire des entreprises (REQ), même si rien n’a changé. Pour la plupart des sociétés, elle se fait avec la déclaration de revenus du Québec (CO-17) : on parle d’entreprise « jumelée ».</p>
<h2>Votre situation</h2><ol class="gsteps">
<li><b>Rien n’a changé au registre</b><p>Nous cochons la case prévue dans votre déclaration de revenus du Québec (CO-17 pour une société) : la mise à jour annuelle est faite en même temps, et les droits annuels sont payés avec la déclaration.</p></li>
<li><b>Quelque chose a changé</b><p>Adresse, administrateurs, actionnaires principaux, activités, nombre d’employés : la mise à jour se fait en ligne dans <em>Mon bureau</em> du Registraire, avec votre NEQ et votre code clicSÉQUR. Nous pouvons la produire pour vous.</p></li>
<li><b>Un changement en cours d’année</b><p>Un changement d’administrateur ou d’adresse en dehors de la période de mise à jour annuelle se déclare sans tarder, par une déclaration de mise à jour courante dans Mon bureau.</p></li>
</ol>
<div class="tip"><strong>Quelle est votre date limite?</strong> Elle figure à l’état des renseignements de votre entreprise au registre, sous « Date de fin de la période de production de la déclaration de mise à jour annuelle ». Une production tardive entraîne une pénalité (pour une société, 50 % des droits annuels d’immatriculation).</div>
<h2>Ce qu’il faut nous dire</h2>
<p>Quand nous préparons vos états financiers, nous vous demandons de confirmer les renseignements au registre. Si quelque chose a changé, écrivez-nous dans votre <a href="{APPURL}/portail.html">portail client</a> : nous ferons la mise à jour.</p>
<div class="src"><strong>Sources officielles</strong> · <a href="https://www.quebec.ca/entreprises-et-travailleurs-autonomes/mettre-a-jour-informations/declaration-mise-a-jour/annuelle" rel="noopener">Déclaration de mise à jour annuelle</a> · <a href="https://www.quebec.ca/entreprises-et-travailleurs-autonomes/mettre-a-jour-informations/declaration-mise-a-jour/courante" rel="noopener">Déclaration de mise à jour courante</a></div>'''),

 dict(slug='acomptes-provisionnels', cat='Particuliers et entreprises', titre='Les acomptes provisionnels : qui doit payer, et quand',
  resume='Éviter les intérêts quand vous avez beaucoup d’impôt à payer à la fin de l’année : travailleurs autonomes, retraités, sociétés.',
  corps=f'''
<p class="lede">Si votre impôt n’est pas retenu à la source (travail autonome, revenus de location, placements, pension sans retenue), l’ARC et Revenu Québec vous demandent de le payer d’avance, par acomptes. Les sociétés aussi paient leur impôt par acomptes.</p>
<h2>Particuliers</h2><ol class="gsteps">
<li><b>Êtes-vous visé?</b><p>Si vous habitez au Québec, le seuil est de 1 800 $, au fédéral comme au Québec, et il s’applique séparément à chaque gouvernement : vous êtes visé si votre impôt net à payer dépasse 1 800 $ pour l’année en cours et pour l’une des deux années précédentes. Les gouvernements vous envoient un rappel avec les montants suggérés.</p></li>
<li><b>Les dates</b><p>Les 15 mars, 15 juin, 15 septembre et 15 décembre.</p></li>
<li><b>Le montant</b><p>Payer le montant du rappel vous protège des intérêts, même si votre impôt réel est plus élevé. Si vos revenus baissent, vous pouvez payer moins : demandez-nous le calcul.</p></li>
</ol>
<h2>Sociétés</h2>
<p>Une société paie en général ses acomptes chaque mois (ou chaque trimestre pour certaines petites sociétés privées), à l’ARC et à Revenu Québec. Le solde est dû deux ou trois mois après la fin de l’exercice, même si la déclaration se produit plus tard. Nous vous donnons les montants et les dates dans votre portail client, à la section <em>Échéancier</em>.</p>
<div class="tip"><strong>Comment payer?</strong> Avec le bon fournisseur « acomptes provisionnels » dans votre banque en ligne : voyez <a href="payer-arc-revenu-quebec.html">Payer l’ARC et Revenu Québec</a>.</div>
<div class="src"><strong>Sources officielles</strong> · <a href="https://www.canada.ca/impots-acomptes-provisionnels" rel="noopener">ARC — Acomptes provisionnels</a> · <a href="{RQ}/citoyens/declaration-de-revenus/payer-ou-etre-rembourse/acomptes-provisionnels/" rel="noopener">Revenu Québec — Acomptes provisionnels</a></div>'''),

 dict(slug='inscription-tps-tvq', cat='Entreprises', titre='S’inscrire à la TPS et à la TVQ',
  resume='Le seuil de 30 000 $, l’inscription volontaire, et ce que l’inscription change pour vos factures.',
  corps=f'''
<p class="lede">Au Québec, Revenu Québec gère à la fois la TPS et la TVQ : une seule inscription, une seule déclaration. Vous devez vous inscrire dès que vos ventes taxables dépassent 30 000 $ sur quatre trimestres consécutifs.</p>
<h2>Devez-vous vous inscrire?</h2><ol class="gsteps">
<li><b>Ventes de plus de 30 000 $</b><p>L’inscription est obligatoire. Vous percevez les taxes à partir de la vente qui vous fait dépasser le seuil.</p></li>
<li><b>Ventes de 30 000 $ ou moins</b><p>Vous êtes « petit fournisseur » : l’inscription est facultative. S’inscrire permet de récupérer les taxes payées sur vos achats, mais vous devez alors facturer les taxes à vos clients.</p></li>
<li><b>Services exonérés</b><p>Certains services ne sont pas taxables (soins de santé, services financiers, location résidentielle) : l’inscription ne s’applique alors pas, ou seulement en partie.</p></li>
</ol>
<h2>Après l’inscription</h2>
<ul><li>Inscrivez vos numéros de TPS et de TVQ sur toutes vos factures.</li><li>Ajoutez la TPS (5 %) et la TVQ (9,975 %) à vos prix taxables.</li><li>Gardez vos factures d’achats : elles donnent droit aux crédits de taxe sur les intrants.</li><li>Produisez vos déclarations à la fréquence attribuée (mensuelle, trimestrielle ou annuelle) : nous les préparons pour vous à partir des documents déposés dans votre portail.</li></ul>
<div class="tip"><strong>Méthode rapide.</strong> Pour une petite entreprise, la méthode rapide de comptabilité peut simplifier les calculs et réduire les taxes à remettre. Nous vérifions si elle est avantageuse pour vous.</div>
<p>Nous pouvons faire l’inscription pour vous : écrivez-nous dans votre <a href="{APPURL}/portail.html">portail client</a>.</p>
<div class="src"><strong>Sources officielles</strong> · <a href="{RQ}/entreprises/cycle-de-vie/demarrer-une-entreprise/inscription-aux-fichiers-de-revenu-quebec/" rel="noopener">Inscription aux fichiers de Revenu Québec</a> · <a href="https://www.canada.ca/fr/services/impots/tpstvh.html" rel="noopener">TPS/TVH pour les entreprises</a></div>'''),
]
