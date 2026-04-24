-- Création des tables pour le système G3
-- Basé sur l'image et les modèles créés

-- 1. Table enqueteurs
CREATE TABLE IF NOT EXISTS enqueteurs (
    id SERIAL PRIMARY KEY,
    nom_fr VARCHAR(100) NOT NULL,
    nom_ar VARCHAR(100) NOT NULL,
    prenom_fr VARCHAR(100) NOT NULL,
    prenom_ar VARCHAR(100) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    telephone VARCHAR(20),
    status BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 2. Table recensements
CREATE TABLE IF NOT EXISTS recensements (
    id SERIAL PRIMARY KEY,
    campagne_id INTEGER NOT NULL,
    exploitation_id INTEGER NOT NULL,
    recenseur_id INTEGER NOT NULL,
    controleur_id INTEGER,
    date_recensement DATE NOT NULL,
    date_controle DATE,
    status_id INTEGER NOT NULL,
    
    FOREIGN KEY (recenseur_id) REFERENCES enqueteurs(id)
);

-- 3. Table recensement_campagnes
CREATE TABLE IF NOT EXISTS recensement_campagnes (
    id SERIAL PRIMARY KEY,
    nom_fr VARCHAR(150) NOT NULL,
    nom_ar VARCHAR(150),
    annee INTEGER NOT NULL UNIQUE,
    date_debut DATE,
    date_fin DATE
);

-- 4. Table recensement_statuses
CREATE TABLE IF NOT EXISTS recensement_statuses (
    id SERIAL PRIMARY KEY,
    nom_fr VARCHAR(50) NOT NULL,
    nom_ar VARCHAR(50)
);

-- 5. Table superficies
CREATE TABLE IF NOT EXISTS superficies (
    id SERIAL PRIMARY KEY,
    recensement_id INTEGER NOT NULL,
    type_superficie_id INTEGER NOT NULL,
    surface_sec DECIMAL(12,2),
    surface_irrigue DECIMAL(12,2),
    
    FOREIGN KEY (recensement_id) REFERENCES recensements(id)
);

-- 6. Table type_superficies
CREATE TABLE IF NOT EXISTS type_superficies (
    id SERIAL PRIMARY KEY,
    nom_fr VARCHAR(150) NOT NULL,
    nom_ar VARCHAR(150),
    categorie VARCHAR(50)
);

-- 7. Table cultures
CREATE TABLE IF NOT EXISTS cultures (
    id SERIAL PRIMARY KEY,
    recensement_id INTEGER NOT NULL,
    type_culture_id INTEGER NOT NULL,
    surface_sec DECIMAL(12,2),
    surface_irrigue DECIMAL(12,2),
    surface_intercalaire DECIMAL(12,2),
    
    FOREIGN KEY (recensement_id) REFERENCES recensements(id)
);

-- 8. Table type_cultures
CREATE TABLE IF NOT EXISTS type_cultures (
    id SERIAL PRIMARY KEY,
    categorie_id INTEGER NOT NULL,
    nom_fr VARCHAR(150) NOT NULL,
    nom_ar VARCHAR(150)
);

-- 9. Table categorie_cultures
CREATE TABLE IF NOT EXISTS categorie_cultures (
    id SERIAL PRIMARY KEY,
    nom_fr VARCHAR(150) NOT NULL,
    nom_ar VARCHAR(150)
);

-- 10. Table arbres
CREATE TABLE IF NOT EXISTS arbres (
    id SERIAL PRIMARY KEY,
    recensement_id INTEGER NOT NULL,
    type_arbre_id INTEGER NOT NULL,
    nombre INTEGER,
    
    FOREIGN KEY (recensement_id) REFERENCES recensements(id)
);

-- 11. Table type_arbres
CREATE TABLE IF NOT EXISTS type_arbres (
    id SERIAL PRIMARY KEY,
    nom_fr VARCHAR(150) NOT NULL,
    nom_ar VARCHAR(150)
);

-- Insertion des données de base
INSERT INTO recensement_statuses(nom_fr, nom_ar) VALUES
('En cours', 'قيد الإنجاز'),
('Recensé', 'تم الإحصاء'),
('Contrôlé', 'تم المراقبة'),
('Validé', 'تم الاعتماد'),
('Rejeté', 'مرفوض');

INSERT INTO recensement_campagnes(
 nom_fr,
 nom_ar,
 annee,
 date_debut,
 date_fin
)
VALUES
(
'Recensement Agricole 2025',
'الإحصاء الفلاحي 2025',
2025,
'2025-01-01',
'2025-12-31'
);

INSERT INTO type_superficies(nom_fr, nom_ar, categorie) VALUES
('Cultures herbacées', 'محاصيل عشبية', 'SAU'),
('Terres en jachère', 'أراضي بور', 'SAU'),
('Cultures pérennes', 'محاصيل دائمة', 'SAU'),
('Prairies naturelles', 'مروج طبيعية', 'SAU'),
('Pacages et parcours', 'مراعي', 'SAT'),
('Surfaces improductives', 'مساحات غير منتجة', 'SAT'),
('Terres forestières', 'أراضي الغابات', 'SAT');

INSERT INTO categorie_cultures(nom_fr, nom_ar) VALUES
('Céréales', 'الحبوب'),
('Légumineuses sèches', 'البقول الجافة'),
('Cultures industrielles', 'المحاصيل الصناعية'),
('Cultures fourragères', 'المحاصيل العلفية'),
('Cultures maraîchères', 'الخضر'),
('Cultures condimentaires', 'التوابل'),
('Plantes aromatiques et médicinales', 'النباتات العطرية والطبية'),
('Autres cultures', 'محاصيل أخرى');

INSERT INTO type_cultures(categorie_id, nom_fr, nom_ar) VALUES
(1,'Blé dur','قمح صلب'),
(1,'Blé tendre','قمح لين'),
(1,'Orge','شعير'),
(1,'Avoine','شوفان'),
(1,'Maïs grain','ذرة'),
(1,'Sorgho','ذرة رفيعة'),
(1,'Mil','دخن'),
(1,'Triticale','تريتيكال');

INSERT INTO type_cultures(categorie_id, nom_fr, nom_ar) VALUES
(2,'Pois chiche','حمص'),
(2,'Lentilles','عدس'),
(2,'Fève','فول'),
(2,'Féverole','فول علفي'),
(2,'Haricot sec','فاصوليا جافة'),
(2,'Pois sec','بازلاء جافة'),
(2,'Lupin','ترمس');

INSERT INTO type_arbres(nom_fr, nom_ar) VALUES
('Olivier','زيتون'),
('Figuier','تين'),
('Agrumes','حمضيات'),
('Pommier','تفاح'),
('Amandier','لوز'),
('Palmier dattier','نخيل'),
('Grenadier','رمان'),
('Caroubier','خروب'),
('Autres arbres','أشجار أخرى');

-- Vérification finale
SELECT 'Tables G3 créées avec succès' as status;
SELECT table_name FROM information_schema.tables 
WHERE table_schema = 'public' 
AND table_name IN ('enqueteurs', 'recensements', 'superficies', 'cultures', 'arbres', 
                  'type_superficies', 'type_cultures', 'categorie_cultures', 'type_arbres',
                  'recensement_campagnes', 'recensement_statuses')
ORDER BY table_name;
