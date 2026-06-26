import tkinter as tk
from tkinter import ttk
import random

# Daftar nama depan, tengah, dan belakang umum dari berbagai negara
names_data = {
    'Indonesia': {
        'first': ['Budi', 'Adi', 'Citra', 'Dewi', 'Siti', 'Wawan'],
        'middle': ['Surya', 'Putra', 'Wati', 'Ayu', 'Lestari'],
        'last': ['Pratama', 'Sari', 'Utama', 'Saputra', 'Wijaya']
    },
    'United States': {
        'first': ['John', 'Michael', 'Emily', 'Sophia', 'James', 'Emma'],
        'middle': ['James', 'Marie', 'Lee', 'Grace', 'Ann'],
        'last': ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones']
    },
    'Japan': {
        'first': ['Hiroshi', 'Takashi', 'Yuki', 'Akira', 'Sakura', 'Haruto'],
        'middle': ['Aki', 'Rin', 'Kai'],
        'last': ['Sato', 'Suzuki', 'Takahashi', 'Tanaka', 'Watanabe']
    },
    'India': {
        'first': ['Raj', 'Anil', 'Priya', 'Anjali', 'Amit', 'Sunita'],
        'middle': ['Kumar', 'Devi', 'Singh'],
        'last': ['Patel', 'Sharma', 'Iyer', 'Gupta', 'Reddy']
    },
    'France': {
        'first': ['Jean', 'Marie', 'Pierre', 'Claude', 'Sophie', 'Julien'],
        'middle': ['Louis', 'Michel', 'Anne'],
        'last': ['Martin', 'Bernard', 'Dubois', 'Leroy', 'Moreau']
    },
    'Germany': {
        'first': ['Hans', 'Peter', 'Anna', 'Laura', 'Karl', 'Ursula'],
        'middle': ['Heinz', 'Fritz', 'Inge'],
        'last': ['Müller', 'Schmidt', 'Schneider', 'Fischer', 'Weber']
    },
    'Afghanistan': {
        'first': ['Ahmad', 'Abdul', 'Hassan', 'Farid', 'Hamid', 'Zahra', 'Fatima', 'Mariam', 'Laila', 'Amina'],
        'middle': ['Jan', 'Gul', 'Khan', 'Bibi'],
        'last': ['Karimi', 'Hosseini', 'Rahimi', 'Ahmadi', 'Saidi']
    },
    'Albania': {
        'first': ['Arben', 'Besnik', 'Dritan', 'Ermal', 'Fatos', 'Lindita', 'Mirjeta', 'Sonila', 'Teuta', 'Valbona'],
        'middle': ['Luan', 'Genti', 'Flori', 'Mira'],
        'last': ['Shehu', 'Leka', 'Hoxha', 'Krasniqi', 'Kurti']
    },
    'Algeria': {
        'first': ['Mohamed', 'Ahmed', 'Mustapha', 'Rachid', 'Kamel', 'Nadia', 'Fatiha', 'Amina', 'Karima', 'Lila'],
        'middle': ['Ali', 'Bachir', 'Samir', 'Khaled'],
        'last': ['Benzema', 'Mahrez', 'Slimani', 'Zidane', 'Feghouli']
    },
    'Andorra': {
        'first': ['Joan', 'Miquel', 'Antoni', 'Pere', 'Josep', 'Anna', 'Maria', 'Montserrat', 'Teresa', 'Dolors'],
        'middle': ['Ferran', 'Gerard', 'Jordi', 'Marta'],
        'last': ['Garcia', 'Martinez', 'Lopez', 'Sanchez', 'Perez']
    },
    'Angola': {
        'first': ['João', 'Manuel', 'Pedro', 'Paulo', 'Luis', 'Ana', 'Maria', 'Joana', 'Laura', 'Teresa'],
        'middle': ['Miguel', 'Filipe', 'Carlos', 'Rosa'],
        'last': ['Silva', 'Fernandes', 'Ribeiro', 'Costa', 'Pereira']
    },
    'Argentina': {
        'first': ['Juan', 'Carlos', 'Jose', 'Luis', 'Jorge', 'Maria', 'Ana', 'Laura', 'Patricia', 'Lucia'],
        'middle': ['Diego', 'Alejandro', 'Fernando', 'Gabriela'],
        'last': ['Gonzalez', 'Rodriguez', 'Martinez', 'Garcia', 'Lopez']
    },
    'Armenia': {
        'first': ['Aram', 'Hayk', 'Narek', 'Vardan', 'Tigran', 'Ani', 'Mariam', 'Narine', 'Lilit', 'Gayane'],
        'middle': ['Karen', 'Sargis', 'Gevorg', 'Lusine'],
        'last': ['Hovhannisyan', 'Grigoryan', 'Sargsyan', 'Hakobyan', 'Harutyunyan']
    },
    'Australia': {
        'first': ['Liam', 'Noah', 'William', 'Jack', 'James', 'Olivia', 'Charlotte', 'Amelia', 'Mia', 'Ava'],
        'middle': ['Alexander', 'Thomas', 'Grace', 'Rose'],
        'last': ['Smith', 'Jones', 'Williams', 'Taylor', 'Brown']
    },
    'Austria': {
        'first': ['Lukas', 'Fabian', 'David', 'Paul', 'Felix', 'Anna', 'Laura', 'Leonie', 'Lena', 'Sarah'],
        'middle': ['Maximilian', 'Simon', 'Emilia', 'Marie'],
        'last': ['Müller', 'Weber', 'Schmid', 'Bauer', 'Wagner']
    },
    'Azerbaijan': {
        'first': ['Ali', 'Elvin', 'Nijat', 'Orkhan', 'Rovshan', 'Aysel', 'Gulnar', 'Leyla', 'Narmin', 'Sabina'],
        'middle': ['Fikret', 'Kamil', 'Naila', 'Sanan'],
        'last': ['Aliyev', 'Huseynov', 'Mammadov', 'Aliyeva', 'Hajiyev']
    },
    'Bahamas': {
        'first': ['John', 'Michael', 'David', 'James', 'Robert', 'Mary', 'Patricia', 'Linda', 'Barbara', 'Elizabeth'],
        'middle': ['Andrew', 'Christopher', 'Joseph', 'George'],
        'last': ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones']
    },
    'Bahrain': {
        'first': ['Ahmed', 'Mohamed', 'Ali', 'Hassan', 'Hussein', 'Fatima', 'Aisha', 'Sara', 'Zainab', 'Maryam'],
        'middle': ['Jassim', 'Nasser', 'Fahad', 'Khalid'],
        'last': ['Al Khalifa', 'Al Dossary', 'Al Balooshi', 'Al Awadhi', 'Al Mulla']
    },
    'Bangladesh': {
        'first': ['Abdul', 'Mohammad', 'Jamal', 'Rafiqul', 'Sultan', 'Fatema', 'Shirin', 'Amina', 'Laila', 'Razia'],
        'middle': ['Karim', 'Rahman', 'Hasan', 'Ali'],
        'last': ['Hossain', 'Chowdhury', 'Mia', 'Sarker', 'Sheikh']
    },
    'Barbados': {
        'first': ['Jason', 'Ryan', 'Matthew', 'Joshua', 'Nathan', 'Jessica', 'Ashley', 'Amanda', 'Sarah', 'Megan'],
        'middle': ['Anthony', 'Alexander', 'Benjamin', 'Daniel'],
        'last': ['Clarke', 'Marshall', 'Smith', 'Jones', 'Williams']
    },
    'Belarus': {
        'first': ['Alexander', 'Sergey', 'Vladimir', 'Dmitry', 'Andrei', 'Olga', 'Natalia', 'Elena', 'Svetlana', 'Tatiana'],
        'middle': ['Ivanovich', 'Petrovich', 'Nikolaevich', 'Vladimirovich'],
        'last': ['Ivanov', 'Petrov', 'Sidorov', 'Kuznetsov', 'Popov']
    },
    'Belgium': {
        'first': ['Liam', 'Lucas', 'Louis', 'Arthur', 'Noah', 'Emma', 'Olivia', 'Louise', 'Alice', 'Julia'],
        'middle': ['Marie', 'Sophie', 'Léon', 'Thomas'],
        'last': ['Peeters', 'Janssens', 'Maes', 'Jacobs', 'Willems']
    },
    'Belize': {
        'first': ['Jose', 'Juan', 'Carlos', 'Luis', 'Jorge', 'Maria', 'Ana', 'Carmen', 'Rosa', 'Gloria'],
        'middle': ['Antonio', 'Francisco', 'Miguel', 'Jesus'],
        'last': ['Martinez', 'Lopez', 'Hernandez', 'Garcia', 'Perez']
    },
    'Benin': {
        'first': ['Yves', 'Paul', 'Jean', 'Eric', 'Joseph', 'Marie', 'Catherine', 'Alice', 'Elisabeth', 'Christine'],
        'middle': ['André', 'Pierre', 'Michel', 'René'],
        'last': ['Houngbédji', 'Ahouandjinou', 'Houssou', 'Agbokou', 'Tossou']
    },
    'Bhutan': {
        'first': ['Tashi', 'Wangchuk', 'Karma', 'Dorji', 'Sangay', 'Dechen', 'Choden', 'Pema', 'Tshering', 'Dema'],
        'middle': ['Namgyal', 'Pelzang', 'Lhendup', 'Yangzom'],
        'last': ['Dorji', 'Wangmo', 'Tshering', 'Choden', 'Pelzang']
    },
    'Bolivia': {
        'first': ['Carlos', 'Jorge', 'Luis', 'Juan', 'Mario', 'Maria', 'Ana', 'Luisa', 'Elena', 'Carmen'],
        'middle': ['Alberto', 'Francisco', 'Antonio', 'Fernando'],
        'last': ['Gonzales', 'Rodriguez', 'Lopez', 'Perez', 'Garcia']
    },
    'Bosnia and Herzegovina': {
        'first': ['Amir', 'Adnan', 'Elvir', 'Dino', 'Faruk', 'Aida', 'Lejla', 'Selma', 'Emina', 'Jasmina'],
        'middle': ['Mujo', 'Suljo', 'Zijo', 'Huso'],
        'last': ['Hadžić', 'Hodžić', 'Bešić', 'Mehić', 'Avdić']
    },
    'Botswana': {
        'first': ['Kabelo', 'Thato', 'Lebo', 'Otsile', 'Thapelo', 'Boitumelo', 'Gontse', 'Lorato', 'Naledi', 'Reitumetse'],
        'middle': ['Kgosi', 'Kabo', 'Thabiso', 'Pule'],
        'last': ['Molefe', 'Nkosi', 'Mokgosi', 'Motsumi', 'Pheko']
    },
    'Brazil': {
        'first': ['Gabriel', 'Miguel', 'Arthur', 'Lucas', 'Matheus', 'Alice', 'Sophia', 'Helena', 'Valentina', 'Laura'],
        'middle': ['Henrique', 'Gomes', 'Almeida', 'Ferreira'],
        'last': ['Silva', 'Santos', 'Oliveira', 'Souza', 'Lima']
    },
    'Brunei': {
        'first': ['Muhammad', 'Ahmad', 'Abdul', 'Hakim', 'Ismail', 'Nur', 'Siti', 'Aminah', 'Fatimah', 'Zainab'],
        'middle': ['Haji', 'Bin', 'Binti', 'Dato'],
        'last': ['Yusof', 'Hassan', 'Ibrahim', 'Rahman', 'Ali']
    },
    'Bulgaria': {
        'first': ['Georgi', 'Ivan', 'Dimitar', 'Petar', 'Hristo', 'Maria', 'Ivanka', 'Elena', 'Vesela', 'Yana'],
        'middle': ['Nikolov', 'Dimitrov', 'Petrov', 'Georgiev'],
        'last': ['Ivanov', 'Georgiev', 'Dimitrov', 'Petrov', 'Nikolov']
    },
    'Burkina Faso': {
        'first': ['Moussa', 'Abdoulaye', 'Oumar', 'Issa', 'Souleymane', 'Aminata', 'Fatoumata', 'Salimata', 'Mariam', 'Aissata'],
        'middle': ['Kouanda', 'Kaboré', 'Zongo', 'Bama'],
        'last': ['Ouédraogo', 'Zongo', 'Kaboré', 'Sanou', 'Bama']
    },
    'Burundi': {
        'first': ['Jean', 'Pierre', 'Claude', 'David', 'Alexis', 'Marie', 'Claudine', 'Chantal', 'Esther', 'Véronique'],
        'middle': ['Ndayizeye', 'Nkurunziza', 'Ndayishimiye', 'Niyonzima'],
        'last': ['Nkurunziza', 'Ndayishimiye', 'Niyonzima', 'Ndikuriyo', 'Ndayizeye']
    },
    'Cabo Verde': {
        'first': ['João', 'Manuel', 'Pedro', 'Paulo', 'José', 'Ana', 'Maria', 'Isabel', 'Sandra', 'Carla'],
        'middle': ['Luis', 'António', 'Miguel', 'Alexandre'],
        'last': ['Silva', 'Fernandes', 'Lima', 'Pereira', 'Monteiro']
    },
    'Cambodia': {
        'first': ['Sok', 'Pisey', 'Rathana', 'Sovan', 'Kosal', 'Chan', 'Srey', 'Kunthea', 'Bopha', 'Dara'],
        'middle': ['Visal', 'Kosal', 'Chenda', 'Veasna'],
        'last': ['Phan', 'Chea', 'Sam', 'Kim', 'Yim']
    },
    'Cameroon': {
        'first': ['Jean', 'Pierre', 'Paul', 'Michel', 'André', 'Marie', 'Louise', 'Anne', 'Elisabeth', 'Catherine'],
        'middle': ['Marc', 'Luc', 'Jacques', 'Christian'],
        'last': ['Ngum', 'Ngole', 'Ebai', 'Mbah', 'Fomunung']
    },
    'Canada': {
        'first': ['Liam', 'Noah', 'William', 'James', 'Benjamin', 'Olivia', 'Emma', 'Charlotte', 'Sophia', 'Amelia'],
        'middle': ['Alexander', 'Michael', 'Grace', 'Rose'],
        'last': ['Smith', 'Brown', 'Tremblay', 'Martin', 'Roy']
    },
    'Central African Republic': {
        'first': ['Jean', 'Paul', 'Albert', 'David', 'Gaston', 'Marie', 'Louise', 'Claudine', 'Yvonne', 'Madeleine'],
        'middle': ['Roger', 'Pierre', 'Joseph', 'Michel'],
        'last': ['Koyara', 'Dologuélé', 'Ziguélé', 'Touadéra', 'Nzapayeké']
    },
    'Chad': {
        'first': ['Mahamat', 'Issa', 'Abdoulaye', 'Youssouf', 'Moussa', 'Amina', 'Fatimé', 'Rachida', 'Hawa', 'Kaltouma'],
        'middle': ['Brahim', 'Oumar', 'Saleh', 'Mahamat'],
        'last': ['Deby', 'Younousmi', 'Abderamane', 'Habré', 'Djimet']
    },
    'Chile': {
        'first': ['Francisco', 'Sebastián', 'Matías', 'Joaquín', 'Martín', 'Sofía', 'Isabella', 'Catalina', 'Valentina', 'Antonia'],
        'middle': ['Andrés', 'Cristóbal', 'Paz', 'Fernanda'],
        'last': ['González', 'Muñoz', 'Rojas', 'Díaz', 'Pérez']
    },
    'China': {
        'first': ['Wei', 'Hua', 'Jie', 'Yong', 'Fang', 'Li', 'Wen', 'Min', 'Jing', 'Lei'],
        'middle': ['Ming', 'Qing', 'Xin', 'Cheng'],
        'last': ['Wang', 'Li', 'Zhang', 'Liu', 'Chen']
    },
    'Colombia': {
        'first': ['Juan', 'Carlos', 'Luis', 'Andrés', 'Jorge', 'Maria', 'Ana', 'Laura', 'Diana', 'Patricia'],
        'middle': ['Felipe', 'José', 'Antonio', 'Camila'],
        'last': ['García', 'Martínez', 'Rodríguez', 'López', 'González']
    },
    'Comoros': {
        'first': ['Ahmed', 'Ali', 'Mohamed', 'Omar', 'Said', 'Fatima', 'Aisha', 'Mariam', 'Zahra', 'Rachida'],
        'middle': ['Jaffar', 'Abdallah', 'Issa', 'Youssouf'],
        'last': ['Madi', 'Abdou', 'Soilihi', 'Djamil', 'Bacar']
    },
    'Congo, Democratic Republic of the': {
        'first': ['Jean', 'Joseph', 'Pierre', 'Michel', 'François', 'Marie', 'Elisabeth', 'Catherine', 'Nathalie', 'Jacqueline'],
        'middle': ['Emmanuel', 'Benoît', 'Alexandre', 'Robert'],
        'last': ['Kabila', 'Tshisekedi', 'Bemba', 'Lumumba', 'Kabila']
    },
    'Congo, Republic of the': {
        'first': ['Jean', 'Paul', 'Pierre', 'Joseph', 'Jacques', 'Marie', 'Claire', 'Sophie', 'Julienne', 'Eliane'],
        'middle': ['Bernard', 'Gabriel', 'Armand', 'Philippe'],
        'last': ['Nguesso', 'Yhombi', 'Kolelas', 'Dzon', 'Itoua']
    },
    'Costa Rica': {
        'first': ['Carlos', 'José', 'Luis', 'Juan', 'Jorge', 'Maria', 'Ana', 'Laura', 'Carmen', 'Sofía'],
        'middle': ['Andrés', 'Fernando', 'Pablo', 'Cristina'],
        'last': ['González', 'Rodríguez', 'Sánchez', 'Jiménez', 'Ramírez']
    },
    'Croatia': {
        'first': ['Ivan', 'Marko', 'Josip', 'Stjepan', 'Tomislav', 'Ana', 'Ivana', 'Marija', 'Katarina', 'Lucija'],
        'middle': ['Ante', 'Luka', 'Nikola', 'Filip'],
        'last': ['Horvat', 'Kovačić', 'Babić', 'Marić', 'Jurić']
    },
    'Cuba': {
        'first': ['José', 'Juan', 'Luis', 'Carlos', 'Manuel', 'Maria', 'Carmen', 'Ana', 'Josefina', 'Elena'],
        'middle': ['Antonio', 'Miguel', 'Francisco', 'Raúl'],
        'last': ['García', 'Rodríguez', 'Martínez', 'López', 'Hernández']
    },
    'Cyprus': {
        'first': ['Andreas', 'Giorgos', 'Christos', 'Ioannis', 'Kyriakos', 'Maria', 'Eleni', 'Andri', 'Sofia', 'Chrysanthi'],
        'middle': ['Nicos', 'Panagiotis', 'Dimitrios', 'Antonis'],
        'last': ['Ioannou', 'Papadopoulos', 'Georgiou', 'Nicolaou', 'Christodoulou']
    },
    'Czech Republic': {
        'first': ['Jan', 'Jakub', 'Tomáš', 'Lukáš', 'Michal', 'Anna', 'Tereza', 'Eliška', 'Adéla', 'Karolína'],
        'middle': ['Jiří', 'Martin', 'Pavel', 'Josef'],
        'last': ['Novák', 'Svoboda', 'Novotný', 'Dvořák', 'Černý']
    },
    'Denmark': {
        'first': ['William', 'Oscar', 'Lucas', 'Victor', 'Alfred', 'Emma', 'Ida', 'Clara', 'Ella', 'Sofia'],
        'middle': ['Alexander', 'Christian', 'Emil', 'Frederik'],
        'last': ['Nielsen', 'Jensen', 'Hansen', 'Pedersen', 'Andersen']
    },
    'Djibouti': {
        'first': ['Abdoulkader', 'Hassan', 'Mahamoud', 'Ahmed', 'Adan', 'Fatouma', 'Asha', 'Nima', 'Hawa', 'Muna'],
        'middle': ['Ali', 'Ismail', 'Youssouf', 'Omar'],
        'last': ['Dahir', 'Hassan', 'Guelleh', 'Bourhan', 'Doualeh']
    },
    'Dominica': {
        'first': ['Liam', 'Jayden', 'Ethan', 'Noah', 'Nathan', 'Emma', 'Olivia', 'Sophia', 'Ava', 'Isabella'],
        'middle': ['James', 'Michael', 'Alexander', 'John'],
        'last': ['Joseph', 'George', 'Alexander', 'Williams', 'Brown']
    },
    'Dominican Republic': {
        'first': ['Juan', 'Carlos', 'Jose', 'Luis', 'Pedro', 'Maria', 'Ana', 'Carmen', 'Juana', 'Rosa'],
        'middle': ['Alberto', 'Francisco', 'Antonio', 'Jesus'],
        'last': ['Gonzalez', 'Rodriguez', 'Martinez', 'Perez', 'Garcia']
    },
    'Democratic Republic of the Congo': {
        'first': ['Jean', 'Joseph', 'Pierre', 'Michel', 'François', 'Marie', 'Elisabeth', 'Catherine', 'Nathalie', 'Jacqueline'],
        'middle': ['Emmanuel', 'Benoît', 'Alexandre', 'Robert'],
        'last': ['Kabila', 'Tshisekedi', 'Bemba', 'Lumumba', 'Kabila']
    },
    'Dominican Republic': {
        'first': ['Juan', 'Carlos', 'Jose', 'Luis', 'Pedro', 'Maria', 'Ana', 'Carmen', 'Juana', 'Rosa'],
        'middle': ['Alberto', 'Francisco', 'Antonio', 'Jesus'],
        'last': ['Gonzalez', 'Rodriguez', 'Martinez', 'Perez', 'Garcia']
    },
    'Denmark': {
        'first': ['William', 'Oscar', 'Lucas', 'Victor', 'Alfred', 'Emma', 'Ida', 'Clara', 'Ella', 'Sofia'],
        'middle': ['Alexander', 'Christian', 'Emil', 'Frederik'],
        'last': ['Nielsen', 'Jensen', 'Hansen', 'Pedersen', 'Andersen']
    },
    'Dominica': {
        'first': ['Liam', 'Jayden', 'Ethan', 'Noah', 'Nathan', 'Emma', 'Olivia', 'Sophia', 'Ava', 'Isabella'],
        'middle': ['James', 'Michael', 'Alexander', 'John'],
        'last': ['Joseph', 'George', 'Alexander', 'Williams', 'Brown']
    },
    'East Timor': {
        'first': ['Antonio', 'Jose', 'Manuel', 'Pedro', 'Joao', 'Maria', 'Ana', 'Isabel', 'Teresa', 'Lucia'],
        'middle': ['Carlos', 'Fernando', 'Miguel', 'Paulo'],
        'last': ['Guterres', 'Soares', 'Lopes', 'Pereira', 'Fernandes']
    },
    'Ecuador': {
        'first': ['Juan', 'Carlos', 'Luis', 'Jose', 'Jorge', 'Maria', 'Ana', 'Isabel', 'Carmen', 'Luisa'],
        'middle': ['Alberto', 'Francisco', 'Andres', 'Ricardo'],
        'last': ['Garcia', 'Rodriguez', 'Martinez', 'Perez', 'Gonzalez']
    },
    'Egypt': {
        'first': ['Mohamed', 'Ahmed', 'Hassan', 'Omar', 'Khaled', 'Fatma', 'Amina', 'Sara', 'Hana', 'Mariam'],
        'middle': ['Mahmoud', 'Ibrahim', 'Ali', 'Youssef'],
        'last': ['El-Sayed', 'Hussein', 'Mahmoud', 'Abdallah', 'Youssef']
    },
    'El Salvador': {
        'first': ['Juan', 'Carlos', 'Jose', 'Luis', 'Pedro', 'Maria', 'Ana', 'Carmen', 'Rosa', 'Gloria'],
        'middle': ['Antonio', 'Miguel', 'Francisco', 'Raul'],
        'last': ['Garcia', 'Rodriguez', 'Martinez', 'Lopez', 'Hernandez']
    },
    'Equatorial Guinea': {
        'first': ['Juan', 'Carlos', 'Jose', 'Pedro', 'Francisco', 'Maria', 'Ana', 'Isabel', 'Carmen', 'Teresa'],
        'middle': ['Antonio', 'Luis', 'Miguel', 'Fernando'],
        'last': ['Obiang', 'Nguema', 'Mbasogo', 'Asumu', 'Biyogo']
    },
    'Eritrea': {
        'first': ['Abraham', 'Berhane', 'Dawit', 'Fitsum', 'Habte', 'Mariam', 'Selam', 'Aman', 'Yohannes', 'Zeru'],
        'middle': ['Ghebre', 'Tesfaye', 'Haile', 'Gebre'],
        'last': ['Tekle', 'Gebremedhin', 'Kidane', 'Mehari', 'Tesfay']
    },
    'Estonia': {
        'first': ['Mihkel', 'Kristjan', 'Rasmus', 'Martin', 'Sander', 'Laura', 'Katrin', 'Liis', 'Anna', 'Mari'],
        'middle': ['Tanel', 'Aivar', 'Toomas', 'Jaanus'],
        'last': ['Tamm', 'Kask', 'Saar', 'Sepp', 'Rebane']
    },
    'Eswatini': {
        'first': ['Sibusiso', 'Sipho', 'Thabo', 'Bongani', 'Nkululeko', 'Zandile', 'Thandeka', 'Nokuthula', 'Nompumelelo', 'Sizakele'],
        'middle': ['Dlamini', 'Mamba', 'Simelane', 'Shongwe'],
        'last': ['Dlamini', 'Simelane', 'Mamba', 'Shongwe', 'Mahlangu']
    },
    'Ethiopia': {
        'first': ['Abebe', 'Bekele', 'Tsegaye', 'Mulu', 'Girma', 'Aster', 'Biruk', 'Kidus', 'Selam', 'Yeshi'],
        'middle': ['Kebede', 'Haile', 'Tesfaye', 'Wolde'],
        'last': ['Mekonnen', 'Girma', 'Wolde', 'Kebede', 'Abebe']
    },
    'Fiji': {
        'first': ['John', 'David', 'James', 'Michael', 'Daniel', 'Mary', 'Sarah', 'Lydia', 'Anna', 'Sophie'],
        'middle': ['Joseph', 'Samuel', 'Peter', 'William'],
        'last': ['Nawadra', 'Kumar', 'Reddy', 'Singh', 'Druadrua']
    },
    'Finland': {
        'first': ['Mikko', 'Jari', 'Antti', 'Matti', 'Pekka', 'Sanna', 'Anna', 'Maria', 'Kaisa', 'Leena'],
        'middle': ['Juhani', 'Matti', 'Timo', 'Pekka'],
        'last': ['Virtanen', 'Niemi', 'Mäkelä', 'Koskinen', 'Salminen']
    },
    'France': {
        'first': ['Jean', 'Pierre', 'Louis', 'Henri', 'Jacques', 'Marie', 'Sophie', 'Claire', 'Isabelle', 'Catherine'],
        'middle': ['Michel', 'Louis', 'Robert', 'Paul'],
        'last': ['Dupont', 'Leroy', 'Dubois', 'Moreau', 'Lemoine']
    },
    'Gabon': {
        'first': ['Jean', 'Paul', 'Pierre', 'Joseph', 'Samuel', 'Marie', 'Amina', 'Nadia', 'Claudine', 'Fatima'],
        'middle': ['Yves', 'Omar', 'Ngoma', 'Ali'],
        'last': ['Moukouéké', 'Obiang', 'Koumba', 'Minko', 'Nzeng']
    },
    'Gambia': {
        'first': ['Alieu', 'Musa', 'Baba', 'Omar', 'Fatou', 'Aissatou', 'Binta', 'Mariama', 'Sofia', 'Aminata'],
        'middle': ['Jallow', 'Sanyang', 'Fofana', 'Dawda'],
        'last': ['Bojang', 'Jobe', 'Faal', 'Sonko', 'Senghore']
    },
    'Georgia': {
        'first': ['Nino', 'Irakli', 'Giorgi', 'Lasha', 'Mariam', 'Keti', 'Davit', 'Elene', 'Levan', 'Salome'],
        'middle': ['Tornike', 'Vano', 'Nika', 'Givi'],
        'last': ['Berdzenishvili', 'Nikoladze', 'Papashvili', 'Javakhishvili', 'Tskhakaya']
    },
    'Germany': {
        'first': ['Hans', 'Peter', 'Michael', 'Thomas', 'Stefan', 'Anna', 'Laura', 'Maria', 'Sophie', 'Emma'],
        'middle': ['Friedrich', 'Heinrich', 'Johann', 'Lukas'],
        'last': ['Müller', 'Schmidt', 'Schneider', 'Fischer', 'Weber']
    },
    'Ghana': {
        'first': ['Kwame', 'Kofi', 'Ama', 'Akosua', 'Yaa', 'Esi', 'Kwaku', 'Afia', 'Abena', 'Akua'],
        'middle': ['Mensah', 'Adom', 'Osei', 'Boakye'],
        'last': ['Boateng', 'Osei', 'Agyeman', 'Owusu', 'Antwi']
    },
    'Greece': {
        'first': ['Yannis', 'Nikos', 'Georgios', 'Kostas', 'Dimitris', 'Maria', 'Elena', 'Katerina', 'Sophia', 'Eleni'],
        'middle': ['Andreas', 'Christos', 'Ioannis', 'Panagiotis'],
        'last': ['Papadopoulos', 'Nikolaidis', 'Georgiadis', 'Pappas', 'Kotsias']
    },
    'Grenada': {
        'first': ['John', 'Michael', 'David', 'Paul', 'James', 'Maria', 'Anne', 'Patricia', 'Carmen', 'Sophie'],
        'middle': ['Pierre', 'Joseph', 'Edward', 'Julian'],
        'last': ['Joseph', 'Gittens', 'James', 'Williams', 'Gordon']
    },
    'Guatemala': {
        'first': ['José', 'Carlos', 'Juan', 'Luis', 'Miguel', 'María', 'Ana', 'Laura', 'Isabel', 'Carmen'],
        'middle': ['Antonio', 'Francisco', 'Eduardo', 'Ricardo'],
        'last': ['García', 'Lopez', 'Martínez', 'Hernández', 'Guzmán']
    },
    'Guinea': {
        'first': ['Ibrahima', 'Sadio', 'Mohamed', 'Abdoulaye', 'Fanta', 'Aissatou', 'Nafi', 'Mariam', 'Kadiatou', 'Fatou'],
        'middle': ['Boubacar', 'Sekou', 'Yaya', 'Sory'],
        'last': ['Diallo', 'Barry', 'Sow', 'Camara', 'Kaba']
    },
    'Guinea-Bissau': {
        'first': ['Jorge', 'Manuel', 'Carlos', 'Pedro', 'Fatou', 'Aissatou', 'Mariam', 'Zainab', 'Binta', 'Nafissatou'],
        'middle': ['Amadou', 'Sadio', 'Ibrahima', 'Moussa'],
        'last': ['Barros', 'Santos', 'Neto', 'Dabo', 'Camara']
    },
    'Guyana': {
        'first': ['John', 'David', 'Michael', 'Paul', 'James', 'Maria', 'Sophie', 'Anna', 'Elena', 'Carmen'],
        'middle': ['Alex', 'Daniel', 'Peter', 'Julian'],
        'last': ['Persaud', 'Singh', 'Deo', 'Ram', 'Mohamed']
    },
    'Haiti': {
        'first': ['Jean', 'Pierre', 'Michel', 'Frantz', 'Joseph', 'Marie', 'Sophia', 'Isabel', 'Eliane', 'Nadia'],
        'middle': ['Claude', 'Jacques', 'Emmanuel', 'Georges'],
        'last': ['Jean-Baptiste', 'Pierre-Louis', 'Toussaint', 'Dumont', 'Lafleur']
    },
    'Honduras': {
        'first': ['Carlos', 'Jose', 'Juan', 'Luis', 'David', 'Maria', 'Ana', 'Rosa', 'Carmen', 'Isabel'],
        'middle': ['Antonio', 'Francisco', 'Manuel', 'Ricardo'],
        'last': ['Garcia', 'Martinez', 'Lopez', 'Hernandez', 'Perez']
    },
    'Hungary': {
        'first': ['Istvan', 'Janos', 'Laszlo', 'Peter', 'Zoltan', 'Eva', 'Katalin', 'Ilona', 'Anna', 'Maria'],
        'middle': ['Miklos', 'Ferenc', 'Tamas', 'Gyorgy'],
        'last': ['Nagy', 'Kovacs', 'Szabo', 'Toth', 'Varga']
    },
    'Iceland': {
        'first': ['Jon', 'Gunnar', 'Einar', 'Olafur', 'Sigurdur', 'Anna', 'Sigridur', 'Kristin', 'Gudrun', 'Katrin'],
        'middle': ['Thor', 'Eirik', 'Leifur', 'Bjorn'],
        'last': ['Jonsson', 'Gunnarsson', 'Einarsson', 'Olafsson', 'Sigurdsson']
    },
    'India': {
        'first': ['Amit', 'Rajesh', 'Sanjay', 'Rahul', 'Vikram', 'Priya', 'Anita', 'Sita', 'Pooja', 'Meera'],
        'middle': ['Kumar', 'Singh', 'Verma', 'Patel'],
        'last': ['Sharma', 'Gupta', 'Reddy', 'Nair', 'Chopra']
    },
    'Indonesia': {
        'first': ['Budi', 'Agus', 'Joko', 'Sari', 'Dewi', 'Ayu', 'Rini', 'Fitri', 'Wati', 'Yanti'],
        'middle': ['Susanto', 'Hendrawan', 'Setiawan', 'Wijaya'],
        'last': ['Sutanto', 'Wibowo', 'Prasetyo', 'Saputra', 'Santoso']
    },
    'Iran': {
        'first': ['Ali', 'Reza', 'Mohammad', 'Hossein', 'Ahmad', 'Fatemeh', 'Maryam', 'Zahra', 'Parisa', 'Neda'],
        'middle': ['Javad', 'Hassan', 'Mehdi', 'Farid'],
        'last': ['Mohammadi', 'Ahmadi', 'Hosseini', 'Alavi', 'Rashidi']
    },
    'Iraq': {
        'first': ['Ahmed', 'Ali', 'Hassan', 'Hussein', 'Mohammad', 'Fatima', 'Aisha', 'Zainab', 'Layla', 'Nour'],
        'middle': ['Abbas', 'Karim', 'Jassim', 'Sami'],
        'last': ['Al-Maliki', 'Al-Hashimi', 'Al-Sadr', 'Al-Jabouri', 'Al-Dulaimi']
    },
    'Ireland': {
        'first': ['Liam', 'Sean', 'Patrick', 'Conor', 'James', 'Emma', 'Sarah', 'Ciara', 'Saoirse', 'Aoife'],
        'middle': ['Michael', 'John', 'Thomas', 'Daniel'],
        'last': ['Murphy', 'O\'Brien', 'Kelly', 'Ryan', 'O\'Sullivan']
    },
    'Israel': {
        'first': ['David', 'Moshe', 'Yosef', 'Avi', 'Itzhak', 'Sarah', 'Rivka', 'Leah', 'Esther', 'Miriam'],
        'middle': ['Yaakov', 'Shlomo', 'Yitzhak', 'Eliyahu'],
        'last': ['Cohen', 'Levi', 'Mizrahi', 'Katz', 'Ben-David']
    },
    'Italy': {
        'first': ['Marco', 'Luca', 'Giovanni', 'Francesco', 'Roberto', 'Maria', 'Giulia', 'Anna', 'Laura', 'Sofia'],
        'middle': ['Antonio', 'Paolo', 'Angelo', 'Giuseppe'],
        'last': ['Rossi', 'Russo', 'Ferrari', 'Esposito', 'Bianchi']
    },
    'Ivory Coast': {
        'first': ['Kouadio', 'Yao', 'Koffi', 'Kouame', 'Konan', 'Adjoua', 'Ahoua', 'Akissi', 'Ami', 'Kone'],
        'middle': ['Mamadou', 'Lamine', 'Abou', 'Fofana'],
        'last': ['Traore', 'Kone', 'Coulibaly', 'Diabate', 'Diarra']
    },
    'Jamaica': {
        'first': ['Devon', 'Rohan', 'Omar', 'Andre', 'Leroy', 'Shanice', 'Tanya', 'Yasmin', 'Nadine', 'Simone'],
        'middle': ['Lloyd', 'Anthony', 'Leon', 'Wayne'],
        'last': ['Brown', 'Williams', 'Smith', 'Campbell', 'Johnson']
    },
    'Japan': {
        'first': ['Haruto', 'Ren', 'Yuto', 'Sota', 'Yuki', 'Yui', 'Hina', 'Sakura', 'Rin', 'Mio'],
        'middle': ['Kazu', 'Taro', 'Hiro', 'Jiro'],
        'last': ['Sato', 'Suzuki', 'Takahashi', 'Tanaka', 'Watanabe']
    },
    'Jordan': {
        'first': ['Ahmed', 'Mohammad', 'Yousef', 'Omar', 'Khaled', 'Amina', 'Hana', 'Fatima', 'Sara', 'Rania'],
        'middle': ['Mahmoud', 'Ali', 'Hussein', 'Sami'],
        'last': ['Al-Masri', 'Al-Tal', 'Al-Zoubi', 'Al-Nabulsi', 'Al-Hussein']
    },
    'Kazakhstan': {
        'first': ['Alikhan', 'Miras', 'Ernar', 'Arman', 'Sanzhar', 'Ainur', 'Aigerim', 'Dana', 'Madina', 'Zhanel'],
        'middle': ['Bakhyt', 'Daulet', 'Erlan', 'Yerbol'],
        'last': ['Nurgaliyev', 'Yessimov', 'Abdrakhmanov', 'Akhmetov', 'Suleimenov']
    },
    'Kenya': {
        'first': ['Mwangi', 'Wanjiru', 'Kamau', 'Wairimu', 'Otieno', 'Achieng', 'Ndungu', 'Njeri', 'Wafula', 'Akinyi'],
        'middle': ['Mutua', 'Njoroge', 'Odhiambo', 'Omondi'],
        'last': ['Kariuki', 'Muthoni', 'Owino', 'Wambui', 'Odongo']
    },
    'Kiribati': {
        'first': ['Tereti', 'Teneti', 'Karaiti', 'Tepano', 'Neitai', 'Tereti', 'Kairo', 'Rongoma', 'Bita', 'Maraia'],
        'middle': ['Ioteba', 'Ioane', 'Toakai', 'Tibanga'],
        'last': ['Tengaru', 'Mara', 'Taake', 'Kautoa', 'Ioteba']
    },
    'Kuwait': {
        'first': ['Abdullah', 'Salem', 'Nasser', 'Jassem', 'Khalid', 'Aisha', 'Fatima', 'Maryam', 'Noura', 'Huda'],
        'middle': ['Faisal', 'Mohammed', 'Hamad', 'Saad'],
        'last': ['Al-Sabah', 'Al-Rashid', 'Al-Mutairi', 'Al-Azmi', 'Al-Hajri']
    },
    'Kyrgyzstan': {
        'first': ['Bakyt', 'Chingiz', 'Emil', 'Kubanych', 'Talant', 'Aida', 'Nazira', 'Saltanat', 'Gulnara', 'Asel'],
        'middle': ['Erkin', 'Bekbolot', 'Nurlan', 'Tilek'],
        'last': ['Tursunov', 'Abdullaev', 'Sultanov', 'Bekmamatov', 'Osmonov']
    },
    'Laos': {
        'first': ['Somchai', 'Sombat', 'Keo', 'Kham', 'Sone', 'Malai', 'Vone', 'Souk', 'Mali', 'Phou'],
        'middle': ['Sisay', 'Thong', 'Souvanna', 'Phet'],
        'last': ['Phommasak', 'Sivongsak', 'Bounlome', 'Phetmany', 'Khamphou']
    },
    'Latvia': {
        'first': ['Janis', 'Arturs', 'Martins', 'Andrejs', 'Edgars', 'Anna', 'Liga', 'Marija', 'Sofija', 'Elina'],
        'middle': ['Ivars', 'Eriks', 'Oskars', 'Karlis'],
        'last': ['Berzins', 'Ozols', 'Kalnins', 'Liepa', 'Straume']
    },
    'Lebanon': {
        'first': ['Ali', 'Hassan', 'Mohammad', 'Ahmad', 'Omar', 'Fatima', 'Hana', 'Layla', 'Nour', 'Sara'],
        'middle': ['Karim', 'Jad', 'Rami', 'Sami'],
        'last': ['El-Hassan', 'Nasrallah', 'Kanaan', 'Saliba', 'Abdallah']
    },
    'Lesotho': {
        'first': ['Thabo', 'Lerato', 'Mpho', 'Nthabiseng', 'Motlalepula', 'Palesa', 'Nthabiseng', 'Reitumetse', 'Teboho', 'Lesego'],
        'middle': ['Kabelo', 'Lebohang', 'Mokete', 'Seipati'],
        'last': ['Mokoena', 'Molefe', 'Mofokeng', 'Seema', 'Lerotholi']
    },
    'Liberia': {
        'first': ['James', 'Samuel', 'Thomas', 'Joseph', 'Daniel', 'Grace', 'Mary', 'Esther', 'Ruth', 'Sarah'],
        'middle': ['Anthony', 'George', 'William', 'Henry'],
        'last': ['Johnson', 'Williams', 'Brown', 'Jackson', 'Harris']
    },
    'Libya': {
        'first': ['Ahmed', 'Mohamed', 'Ali', 'Hassan', 'Omar', 'Fatima', 'Aisha', 'Salma', 'Layla', 'Noura'],
        'middle': ['Karim', 'Jamal', 'Faisal', 'Tariq'],
        'last': ['Al-Gaddafi', 'Al-Senussi', 'Al-Megrahi', 'Al-Din', 'Al-Toumi']
    },
    'Liechtenstein': {
        'first': ['Hans', 'Josef', 'Franz', 'Thomas', 'Martin', 'Anna', 'Maria', 'Klara', 'Elisabeth', 'Sophie'],
        'middle': ['Wilhelm', 'Michael', 'Stefan', 'Anton'],
        'last': ['Beck', 'Wagner', 'Kaufmann', 'Hofer', 'Lammer']
    },
    'Lithuania': {
        'first': ['Jonas', 'Darius', 'Tomas', 'Andrius', 'Mantas', 'Asta', 'Rasa', 'Egle', 'Jurga', 'Vaida'],
        'middle': ['Kazys', 'Gediminas', 'Vytautas', 'Antanas'],
        'last': ['Kazlauskas', 'Petrauskas', 'Stankevicius', 'Paulius', 'Vaitkus']
    },
    'Luxembourg': {
        'first': ['Jean', 'Marc', 'Paul', 'Claude', 'Guy', 'Marie', 'Sophie', 'Christine', 'Elisabeth', 'Anne'],
        'middle': ['Henri', 'Luc', 'Charles', 'Pierre'],
        'last': ['Muller', 'Schmit', 'Weber', 'Hoffmann', 'Klein']
    },
    'Madagascar': {
        'first': ['Andry', 'Rado', 'Hery', 'Jean', 'Marc', 'Fara', 'Tiana', 'Aina', 'Sariaka', 'Lova'],
        'middle': ['Raharinaivo', 'Rafalimanana', 'Rakotoarisoa', 'Andriamanjato'],
        'last': ['Rakoto', 'Andrianarivo', 'Ratsimba', 'Rasoanarivo', 'Rajaonarison']
    },
    'Malawi': {
        'first': ['John', 'Chimwemwe', 'Gift', 'Dalitso', 'Kondwani', 'Grace', 'Thandiwe', 'Chikondi', 'Mphatso', 'Loveness'],
        'middle': ['Phiri', 'Banda', 'Moyo', 'Nkhoma'],
        'last': ['Kumwenda', 'Mtambo', 'Chirwa', 'Gondwe', 'Mwase']
    },
    'Malaysia': {
        'first': ['Ahmad', 'Mohd', 'Azman', 'Hafiz', 'Khairul', 'Aishah', 'Farah', 'Nurul', 'Siti', 'Zarina'],
        'middle': ['Hassan', 'Omar', 'Yusuf', 'Rahman'],
        'last': ['Abdullah', 'Ismail', 'Hussein', 'Rahman', 'Mahmud']
    },
    'Maldives': {
        'first': ['Ahmed', 'Mohamed', 'Ali', 'Hussain', 'Ibrahim', 'Aishath', 'Fathimath', 'Shaheedha', 'Aminath', 'Zeenath'],
        'middle': ['Manik', 'Didi', 'Hameed', 'Waheed'],
        'last': ['Faris', 'Naseer', 'Saeed', 'Latheef', 'Mauroof']
    },
    'Mali': {
        'first': ['Moussa', 'Amadou', 'Oumar', 'Boubacar', 'Mamadou', 'Fatoumata', 'Aminata', 'Mariama', 'Awa', 'Sira'],
        'middle': ['Diakite', 'Traore', 'Coulibaly', 'Cisse'],
        'last': ['Keita', 'Diarra', 'Diarra', 'Sissoko', 'Toure']
    },
    'Malta': {
        'first': ['Joseph', 'Michael', 'John', 'David', 'Anthony', 'Maria', 'Carmen', 'Theresa', 'Anna', 'Sophie'],
        'middle': ['Paul', 'James', 'Louis', 'Francis'],
        'last': ['Borg', 'Camilleri', 'Vella', 'Zammit', 'Grech']
    },
    'Marshall Islands': {
        'first': ['Jesse', 'Jina', 'Kwajalein', 'Miko', 'Enoch', 'Lidia', 'Lejla', 'Lani', 'Abby', 'Elise'],
        'middle': ['Jebrik', 'Kabua', 'Jetnil', 'Langin'],
        'last': ['Muller', 'Madarang', 'Keju', 'Lojkar', 'Langidrik']
    },
    'Mauritania': {
        'first': ['Mohamed', 'Ahmed', 'Ali', 'Moustapha', 'Salem', 'Fatimata', 'Aminatou', 'Khadi', 'Mariam', 'Aissata'],
        'middle': ['Ould', 'Mohamed', 'Oumar', 'El-Hadj'],
        'last': ['Abdel', 'Diop', 'Traore', 'Ba', 'Sall']
    },
    'Mauritius': {
        'first': ['Rajesh', 'Ashwin', 'Kavish', 'Vikash', 'Pravin', 'Anjali', 'Kavita', 'Pooja', 'Priya', 'Reena'],
        'middle': ['Ramesh', 'Sunil', 'Kumar', 'Devi'],
        'last': ['Ramlall', 'Gopaul', 'Mungroo', 'Ramnarain', 'Beedassy']
    },
    'Mexico': {
        'first': ['Carlos', 'José', 'Juan', 'Luis', 'Miguel', 'María', 'Ana', 'Guadalupe', 'Rosa', 'Carmen'],
        'middle': ['Antonio', 'Francisco', 'Eduardo', 'Manuel'],
        'last': ['García', 'Martínez', 'López', 'Hernández', 'Pérez']
    },
    'Micronesia': {
        'first': ['John', 'Michael', 'David', 'Paul', 'James', 'Maria', 'Anna', 'Grace', 'Lynn', 'Sophie'],
        'middle': ['Emil', 'Kalwin', 'Santos', 'Tobias'],
        'last': ['Nena', 'Sigrah', 'Hadley', 'Ioanis', 'Lippwe']
    },
    'Moldova': {
        'first': ['Ion', 'Vasile', 'Andrei', 'Sergiu', 'Mihai', 'Elena', 'Maria', 'Ana', 'Valentina', 'Tatiana'],
        'middle': ['Petru', 'Dumitru', 'Alexandru', 'Vladimir'],
        'last': ['Popa', 'Rusu', 'Tudor', 'Munteanu', 'Ciobanu']
    },
    'Monaco': {
        'first': ['Albert', 'Louis', 'Charles', 'André', 'Jean', 'Caroline', 'Charlotte', 'Louise', 'Gabriella', 'Stephanie'],
        'middle': ['Pierre', 'Michel', 'Antoine', 'Henri'],
        'last': ['Grimaldi', 'Blanc', 'Lacoste', 'Dumont', 'Dupont']
    },
    'Mongolia': {
        'first': ['Bat', 'Erdene', 'Togtokh', 'Enkhtuvshin', 'Tumen', 'Saran', 'Bolormaa', 'Narantuya', 'Oyun', 'Enkhtuya'],
        'middle': ['Sukh', 'Chuluun', 'Bayar', 'Batbayar'],
        'last': ['Baatar', 'Ganbold', 'Davaadorj', 'Munkhbat', 'Boldbaatar']
    },
    'Montenegro': {
        'first': ['Marko', 'Nikola', 'Jovan', 'Miloš', 'Aleksandar', 'Milena', 'Jelena', 'Ana', 'Marija', 'Ivana'],
        'middle': ['Petar', 'Vladimir', 'Branko', 'Dragomir'],
        'last': ['Popović', 'Knežević', 'Nikolić', 'Đorđević', 'Ivanović']
    },
    'Morocco': {
        'first': ['Mohamed', 'Ahmed', 'Ali', 'Youssef', 'Hassan', 'Fatima', 'Khadija', 'Aicha', 'Nadia', 'Samira'],
        'middle': ['Mustafa', 'Said', 'Karim', 'Reda'],
        'last': ['El Idrissi', 'El Amrani', 'Benkirane', 'Benjelloun', 'El Fassi']
    },
    'Mozambique': {
        'first': ['Manuel', 'João', 'Carlos', 'José', 'António', 'Maria', 'Ana', 'Carla', 'Elisa', 'Célia'],
        'middle': ['Alberto', 'Domingos', 'Francisco', 'Joaquim'],
        'last': ['Mabunda', 'Ngovene', 'Nhantumbo', 'Muthemba', 'Mucavele']
    },
    'Myanmar': {
        'first': ['Aung', 'Kyaw', 'Min', 'Zaw', 'Hlaing', 'Thiri', 'Nandar', 'Hnin', 'Thin', 'Ei'],
        'middle': ['Moe', 'Htet', 'Tun', 'Lwin'],
        'last': ['Nyunt', 'Htun', 'Soe', 'Oo', 'Naing']
    },
    'Namibia': {
        'first': ['John', 'Samuel', 'Thomas', 'Michael', 'David', 'Maria', 'Anna', 'Esther', 'Ruth', 'Sarah'],
        'middle': ['Kamau', 'Mutua', 'Ngugi', 'Wambui'],
        'last': ['Shikongo', 'Ndjavera', 'Haimbodi', 'Kashikola', 'Shilongo']
    },
    'Nauru': {
        'first': ['Derog', 'Ranin', 'Adeang', 'Enei', 'Deidenang', 'Itaia', 'Ataita', 'Olia', 'Anako', 'Buraro'],
        'middle': ['Awa', 'Duwe', 'Tiba', 'Deidenang'],
        'last': ['Adeang', 'Detudamo', 'Keke', 'Duwe', 'Deidenang']
    },
    'Nepal': {
        'first': ['Suman', 'Ram', 'Krishna', 'Bikash', 'Hari', 'Sita', 'Radha', 'Gita', 'Maya', 'Laxmi'],
        'middle': ['Prasad', 'Bahadur', 'Man', 'Kumar'],
        'last': ['Thapa', 'Rai', 'Tamang', 'Gurung', 'Magar']
    },
    'Netherlands': {
        'first': ['Jan', 'Hendrik', 'Willem', 'Pieter', 'Johan', 'Emma', 'Sophie', 'Anna', 'Maria', 'Lotte'],
        'middle': ['Cornelis', 'Jeroen', 'Martijn', 'Sander'],
        'last': ['de Jong', 'Jansen', 'de Vries', 'Bakker', 'van Dijk']
    },
    'New Zealand': {
        'first': ['James', 'William', 'Oliver', 'Jack', 'Noah', 'Olivia', 'Amelia', 'Charlotte', 'Isla', 'Sophie'],
        'middle': ['John', 'Michael', 'David', 'Robert'],
        'last': ['Smith', 'Williams', 'Taylor', 'Brown', 'Wilson']
    },
    'Nicaragua': {
        'first': ['Carlos', 'José', 'Juan', 'Luis', 'Miguel', 'María', 'Ana', 'Rosa', 'Carmen', 'Juana'],
        'middle': ['Antonio', 'Francisco', 'Eduardo', 'Manuel'],
        'last': ['García', 'Martínez', 'López', 'Hernández', 'Pérez']
    },
    'Niger': {
        'first': ['Ali', 'Oumarou', 'Issoufou', 'Moussa', 'Abdoulaye', 'Fatoumata', 'Amina', 'Mariama', 'Hadiza', 'Ramatou'],
        'middle': ['Souley', 'Boubacar', 'Amadou', 'Mahamane'],
        'last': ['Maiga', 'Diallo', 'Sidibe', 'Coulibaly', 'Diakite']
    },
    'Nigeria': {
        'first': ['Chinedu', 'Oluwaseun', 'Emeka', 'Ngozi', 'Amina', 'Chioma', 'Ada', 'Yemi', 'Folake', 'Nkechi'],
        'middle': ['Ifeanyi', 'Adeola', 'Kelechi', 'Nkem'],
        'last': ['Okafor', 'Balogun', 'Ogunleye', 'Eze', 'Nwankwo']
    },
    'North Macedonia': {
        'first': ['Stefan', 'Marko', 'Nikola', 'Aleksandar', 'Jovan', 'Marija', 'Ana', 'Elena', 'Sofija', 'Ivana'],
        'middle': ['Petar', 'Vladimir', 'Branko', 'Goran'],
        'last': ['Petkovski', 'Stefanovski', 'Ilievski', 'Ristevski', 'Georgievski']
    },
    'Norway': {
        'first': ['Lars', 'Ola', 'Kjetil', 'Magnus', 'Nils', 'Ingrid', 'Solveig', 'Kari', 'Liv', 'Sigrid'],
        'middle': ['Johannes', 'Sverre', 'Erik', 'Morten'],
        'last': ['Hansen', 'Johansen', 'Olsen', 'Larsen', 'Andersen']
    },
    'Oman': {
        'first': ['Ahmed', 'Mohamed', 'Ali', 'Hassan', 'Said', 'Fatima', 'Aisha', 'Salma', 'Khadija', 'Noura'],
        'middle': ['Salim', 'Khalid', 'Hamid', 'Rashid'],
        'last': ['Al-Busaidi', 'Al-Lamki', 'Al-Harthy', 'Al-Farsi', 'Al-Khalili']
    },
    'Pakistan': {
        'first': ['Ahmed', 'Ali', 'Hassan', 'Hussain', 'Aisha', 'Fatima', 'Zainab', 'Maryam', 'Sara', 'Khadija'],
        'middle': ['Khan', 'Raza', 'Nawaz', 'Aziz'],
        'last': ['Butt', 'Chaudhry', 'Siddiqui', 'Malik', 'Iqbal']
    },
    'Palau': {
        'first': ['Ngiraklang', 'Mosiou', 'Emais', 'Temael', 'Sebalt', 'Katarina', 'Mildred', 'Dilukai', 'Mechas', 'Lepeke'],
        'middle': ['Chokai', 'Tmetuchl', 'Remengesau', 'Ucherbelau'],
        'last': ['Remengesau', 'Whipps', 'Isechal', 'Eriich', 'Ngirarsaol']
    },
    'Palestine': {
        'first': ['Mohammad', 'Ahmad', 'Omar', 'Hassan', 'Ali', 'Fatima', 'Aisha', 'Khadija', 'Lina', 'Noor'],
        'middle': ['Salim', 'Yousef', 'Ibrahim', 'Mustafa'],
        'last': ['Hamad', 'Abu', 'Odeh', 'Shalabi', 'Awad']
    },
    'Panama': {
        'first': ['Carlos', 'José', 'Juan', 'Luis', 'Miguel', 'María', 'Ana', 'Rosa', 'Carmen', 'Juana'],
        'middle': ['Antonio', 'Francisco', 'Eduardo', 'Manuel'],
        'last': ['García', 'Martínez', 'López', 'Hernández', 'Pérez']
    },
    'Papua New Guinea': {
        'first': ['John', 'Peter', 'James', 'Michael', 'David', 'Mary', 'Anna', 'Elizabeth', 'Margaret', 'Susan'],
        'middle': ['Kila', 'Wai', 'Mane', 'Ila'],
        'last': ['Kumul', 'Aigilo', 'Kaiwi', 'Raka', 'Marape']
    },
    'Paraguay': {
        'first': ['Carlos', 'José', 'Juan', 'Luis', 'Miguel', 'María', 'Ana', 'Rosa', 'Carmen', 'Juana'],
        'middle': ['Antonio', 'Francisco', 'Eduardo', 'Manuel'],
        'last': ['García', 'Martínez', 'López', 'Hernández', 'Pérez']
    },
    'Peru': {
        'first': ['Carlos', 'José', 'Juan', 'Luis', 'Miguel', 'María', 'Ana', 'Rosa', 'Carmen', 'Juana'],
        'middle': ['Antonio', 'Francisco', 'Eduardo', 'Manuel'],
        'last': ['García', 'Martínez', 'López', 'Hernández', 'Pérez']
    },
    'Philippines': {
        'first': ['Juan', 'Jose', 'Carlos', 'Luis', 'Miguel', 'Maria', 'Ana', 'Rosa', 'Carmen', 'Elena'],
        'middle': ['Santos', 'Cruz', 'Reyes', 'Garcia'],
        'last': ['De La Cruz', 'Garcia', 'Reyes', 'Santos', 'Flores']
    },
    'Poland': {
        'first': ['Jan', 'Piotr', 'Andrzej', 'Krzysztof', 'Marek', 'Anna', 'Maria', 'Katarzyna', 'Agnieszka', 'Magdalena'],
        'middle': ['Tomasz', 'Pawel', 'Michal', 'Lukasz'],
        'last': ['Kowalski', 'Nowak', 'Wojcik', 'Kowalczyk', 'Kaminski']
    },
    'Portugal': {
        'first': ['João', 'José', 'Manuel', 'Carlos', 'Luís', 'Maria', 'Ana', 'Isabel', 'Cristina', 'Helena'],
        'middle': ['António', 'Pedro', 'Miguel', 'Paulo'],
        'last': ['Silva', 'Santos', 'Ferreira', 'Pereira', 'Oliveira']
    },
    'Qatar': {
        'first': ['Abdullah', 'Ahmed', 'Ali', 'Hamad', 'Khalid', 'Maryam', 'Aisha', 'Fatima', 'Noor', 'Sara'],
        'middle': ['Mohammed', 'Nasser', 'Saif', 'Faisal'],
        'last': ['Al-Thani', 'Al-Khalifa', 'Al-Kuwari', 'Al-Mohannadi', 'Al-Suwaidi']
    },
    'Romania': {
        'first': ['Ion', 'Mihai', 'Andrei', 'Gabriel', 'Daniel', 'Maria', 'Elena', 'Ioana', 'Ana', 'Adriana'],
        'middle': ['Florin', 'Stefan', 'Vasile', 'Radu'],
        'last': ['Popescu', 'Ionescu', 'Georgescu', 'Dumitrescu', 'Radu']
    },
    'Russia': {
        'first': ['Ivan', 'Alexei', 'Dmitry', 'Nikolai', 'Sergey', 'Anastasia', 'Olga', 'Maria', 'Elena', 'Svetlana'],
        'middle': ['Aleksandrovich', 'Vladimirovich', 'Igorevich', 'Sergeyevich'],
        'last': ['Ivanov', 'Petrov', 'Sidorov', 'Smirnov', 'Kuznetsov']
    },
    'Rwanda': {
        'first': ['Jean', 'Paul', 'Emmanuel', 'Sylvie', 'Amina', 'Fatima', 'Chantal', 'Alice', 'Rose', 'Beatrice'],
        'middle': ['Rugamba', 'Hakizimana', 'Niyonzima', 'Munyaneza'],
        'last': ['Munyaneza', 'Ndagijimana', 'Mugisha', 'Nkurunziza', 'Niyonzima']
    },
    'Saint Kitts and Nevis': {
        'first': ['John', 'Michael', 'James', 'David', 'Samuel', 'Maria', 'Anna', 'Sarah', 'Jessica', 'Elizabeth'],
        'middle': ['Williams', 'Joseph', 'Smith', 'Harris'],
        'last': ['Nicholls', 'Hodge', 'Davis', 'Pemberton', 'Douglas']
    },
    'Saint Lucia': {
        'first': ['Daniel', 'Michael', 'David', 'Joseph', 'John', 'Maria', 'Emily', 'Anna', 'Sophia', 'Isabella'],
        'middle': ['James', 'Paul', 'Harris', 'Gordon'],
        'last': ['George', 'Joseph', 'Smith', 'James', 'Roberts']
    },
    'Saint Vincent and the Grenadines': {
        'first': ['Kevin', 'Michael', 'John', 'David', 'James', 'Maria', 'Anna', 'Samantha', 'Rachel', 'Asha'],
        'middle': ['Fletcher', 'Brown', 'Green', 'Thompson'],
        'last': ['Browne', 'John', 'King', 'Harris', 'Lynch']
    },
    'Samoa': {
        'first': ['Tuilaepa', 'Lanuola', 'Mao', 'Siaosi', 'Tufui', 'Faumuina', 'Tui', 'Lolo', 'Aiga', 'Faga'],
        'middle': ['Fuatino', 'Solomona', 'Tofa', 'Fetu'],
        'last': ['Tui', 'Afoa', 'Lagi', 'Sa’u', 'Tofa']
    },
    'San Marino': {
        'first': ['Giuseppe', 'Marco', 'Leonardo', 'Francesco', 'Luca', 'Maria', 'Anna', 'Chiara', 'Sofia', 'Giulia'],
        'middle': ['Riccardo', 'Matteo', 'Giovanni', 'Paolo'],
        'last': ['Rossi', 'Bianchi', 'Giannini', 'Bruno', 'Montanari']
    },
    'Sao Tome and Principe': {
        'first': ['Antonio', 'Manuel', 'José', 'Maria', 'Fatima', 'Ana', 'Beatriz', 'Elisa', 'Sofia', 'Isabel'],
        'middle': ['Silva', 'Pinto', 'Ferreira', 'Costa'],
        'last': ['Santos', 'Oliveira', 'Nascimento', 'Cardoso', 'Rodrigues']
    },
    'Saudi Arabia': {
        'first': ['Ahmed', 'Mohammed', 'Ali', 'Hassan', 'Sultan', 'Fatima', 'Aisha', 'Noor', 'Huda', 'Maha'],
        'middle': ['Abdullah', 'Faisal', 'Mansour', 'Saif'],
        'last': ['Al-Farsi', 'Al-Mansoori', 'Al-Saud', 'Al-Jaber', 'Al-Harbi']
    },
    'Senegal': {
        'first': ['Mamadou', 'Oumar', 'Ibrahima', 'Aissatou', 'Fatou', 'Mariama', 'Ndeye', 'Khadijatou', 'Aminata', 'Ramatou'],
        'middle': ['Diarra', 'Thiam', 'Badiane', 'Diallo'],
        'last': ['Fall', 'Ba', 'Diop', 'Sarr', 'Sy']
    },
    'Serbia': {
        'first': ['Nikola', 'Marko', 'Aleksandar', 'Jovan', 'Milan', 'Ana', 'Jelena', 'Marija', 'Ivana', 'Sanja'],
        'middle': ['Petar', 'Vladimir', 'Dragomir', 'Milos'],
        'last': ['Jovanovic', 'Petrovic', 'Nikolic', 'Kostic', 'Markovic']
    },
    'Seychelles': {
        'first': ['Jean', 'Patrick', 'David', 'Michael', 'Paul', 'Marie', 'Monique', 'Danielle', 'Nadia', 'Sophie'],
        'middle': ['Rene', 'Seychellois', 'Baker', 'Lach'],
        'last': ['Seychelles', 'Lafortune', 'Rene', 'D’Offay', 'Savy']
    },
    'Sierra Leone': {
        'first': ['Mohamed', 'Abdul', 'Ibrahim', 'Fatmata', 'Aisha', 'Mariama', 'Amie', 'Isatu', 'Hawa', 'Mariam'],
        'middle': ['Kallon', 'Kamara', 'Jalloh', 'Kanu'],
        'last': ['Bangura', 'Sesay', 'Kamara', 'Koroma', 'Conteh']
    },
    'Singapore': {
        'first': ['John', 'Michael', 'David', 'Peter', 'James', 'Mary', 'Anna', 'Siti', 'Lina', 'Fatima'],
        'middle': ['Tan', 'Lim', 'Chong', 'Ng'],
        'last': ['Tan', 'Ng', 'Chong', 'Lim', 'Lee']
    },
    'Slovakia': {
        'first': ['Marek', 'Juraj', 'Martin', 'Petr', 'Jozef', 'Maria', 'Jana', 'Eva', 'Anna', 'Lenka'],
        'middle': ['Kozak', 'Novak', 'Sulik', 'Hodak'],
        'last': ['Kovac', 'Sulik', 'Novak', 'Hodak', 'Kozak']
    },
    'Slovenia': {
        'first': ['Marko', 'Matej', 'Aleksander', 'Igor', 'David', 'Ana', 'Maja', 'Nina', 'Katarina', 'Jana'],
        'middle': ['Kralj', 'Novak', 'Juvan', 'Perko'],
        'last': ['Kralj', 'Novak', 'Horvat', 'Zupanc', 'Pavlovic']
    },
    'Solomon Islands': {
        'first': ['John', 'Michael', 'David', 'James', 'Mary', 'Anna', 'Sally', 'Rose', 'Elizabeth', 'Sarah'],
        'middle': ['Tara', 'Fata', 'Ifeanyi', 'Nabobo'],
        'last': ['Taro', 'Ratu', 'Kauka', 'Gari', 'Buna']
    },
    'Somalia': {
        'first': ['Mohamed', 'Ahmed', 'Ali', 'Hassan', 'Abdi', 'Amina', 'Fatima', 'Maryan', 'Khadija', 'Nimco'],
        'middle': ['Mohamud', 'Abdullahi', 'Hassan', 'Ali'],
        'last': ['Hussein', 'Mohamed', 'Abdi', 'Ibrahim', 'Ali']
    },
    'South Africa': {
        'first': ['John', 'Michael', 'David', 'James', 'Mary', 'Anna', 'Sarah', 'Zanele', 'Bongiwe', 'Sibongile'],
        'middle': ['Mokoena', 'Nkosi', 'Dlamini', 'Sithole'],
        'last': ['Nkosi', 'Mokoena', 'Dlamini', 'Sithole', 'Khumalo']
    },
    'South Sudan': {
        'first': ['John', 'Peter', 'Michael', 'David', 'Mary', 'Aisha', 'Mariam', 'Fatima', 'Rebecca', 'Grace'],
        'middle': ['Ajak', 'Deng', 'Malo', 'Diu'],
        'last': ['Khamis', 'Makoi', 'Bol', 'Riek', 'Madut']
    },
    'Spain': {
        'first': ['Carlos', 'José', 'Francisco', 'Antonio', 'Manuel', 'María', 'Ana', 'Isabel', 'Laura', 'Sofía'],
        'middle': ['García', 'Martínez', 'Hernández', 'Fernández'],
        'last': ['García', 'Martínez', 'Rodríguez', 'López', 'Gómez']
    },
    'Sri Lanka': {
        'first': ['Saman', 'Pradeep', 'Chandana', 'Dilan', 'Kumara', 'Lakshmi', 'Nimali', 'Shanthi', 'Sujatha', 'Nandani'],
        'middle': ['Perera', 'Fernando', 'Rajapakse', 'Kumar'],
        'last': ['Perera', 'Fernando', 'Rajapakse', 'Gunawardena', 'Wijesinghe']
    },
    'Sudan': {
        'first': ['Mohamed', 'Ahmed', 'Ali', 'Hassan', 'Fatima', 'Aisha', 'Maryam', 'Khadija', 'Nadia', 'Rania'],
        'middle': ['Abdallah', 'Ibrahim', 'Mahmoud', 'Yassin'],
        'last': ['Ibrahim', 'Elhadi', 'Ahmed', 'Abdullah', 'Ali']
    },
    'Suriname': {
        'first': ['John', 'Michael', 'David', 'James', 'Anna', 'Maria', 'Sophie', 'Lisa', 'Laura', 'Kim'],
        'middle': ['Santos', 'Pereira', 'Jung', 'Karim'],
        'last': ['Karamat', 'Hoefdraad', 'Jong', 'Jalim', 'Pandoe']
    },
    'Sweden': {
        'first': ['Lars', 'Erik', 'Anders', 'Per', 'Johan', 'Anna', 'Eva', 'Maria', 'Karin', 'Sara'],
        'middle': ['Jansson', 'Svensson', 'Andersson', 'Olofsson'],
        'last': ['Eriksson', 'Larsson', 'Svensson', 'Johansson', 'Olofsson']
    },
    'Switzerland': {
        'first': ['Hans', 'Peter', 'Thomas', 'Michael', 'Daniel', 'Anna', 'Maria', 'Eva', 'Sophie', 'Claudia'],
        'middle': ['Keller', 'Bucher', 'Schmidt', 'Meyer'],
        'last': ['Müller', 'Meier', 'Schneider', 'Fischer', 'Weber']
    },
    'Taiwan': {
        'first': ['Chen', 'Wang', 'Lin', 'Lee', 'Huang', 'Cheng', 'Chang', 'Liu', 'Hsu', 'Yang'],
        'middle': ['Wei', 'Ming', 'Yuan', 'Tzu'],
        'last': ['Chen', 'Wang', 'Lin', 'Lee', 'Huang']
    },
    'Tajikistan': {
        'first': ['Jamshed', 'Suhrob', 'Rustam', 'Shodmon', 'Gulnoza', 'Zarina', 'Madina', 'Nozim', 'Umed', 'Dilshod'],
        'middle': ['Davlat', 'Isakov', 'Rahmon', 'Nazarov'],
        'last': ['Saidov', 'Nazarov', 'Rahmonov', 'Gulov', 'Jumaev']
    },
    'Tanzania': {
        'first': ['John', 'Peter', 'Moses', 'Aisha', 'Fatuma', 'Sarah', 'Juma', 'Mariam', 'Hassan', 'Sophia'],
        'middle': ['Mwaisango', 'Mbwana', 'Khamis', 'Hussein'],
        'last': ['Mkunda', 'Juma', 'Ndege', 'Msangi', 'Mnyambe']
    },
    'Thailand': {
        'first': ['Somchai', 'Sompong', 'Suwan', 'Nonglak', 'Chada', 'Jintana', 'Sarin', 'Piyaporn', 'Krit', 'Sukanya'],
        'middle': ['Rattana', 'Naris', 'Wong', 'Apichat'],
        'last': ['Siri', 'Nok', 'Kittipong', 'Rung', 'Kunchai']
    },
    'Timor-Leste': {
        'first': ['Xanana', 'Tuarau', 'Maria', 'João', 'Jorge', 'Ana', 'Fatima', 'Nicolau', 'Pedro', 'Helena'],
        'middle': ['Silva', 'Gomes', 'Martins', 'Cunha'],
        'last': ['Lopes', 'Monteiro', 'Gomes', 'Silva', 'Cunha']
    },
    'Togo': {
        'first': ['Kofi', 'Kofi', 'Ekoue', 'Akossiwa', 'Adjoa', 'Efo', 'Kokou', 'Akouvi', 'Gnamien', 'Fafa'],
        'middle': ['Agbessi', 'Ayite', 'Djako', 'Kossi'],
        'last': ['Koffi', 'Koudossou', 'Togbe', 'Amanou', 'Sossou']
    },
    'Tonga': {
        'first': ['Tonga', 'Sione', 'Pele', 'Mele', 'Niko', 'Siaosi', 'Fetu', 'Kava', 'Talia', 'Litia'],
        'middle': ['Si i', 'Taufik', 'Lolohea', 'Puni'],
        'last': ['Tui', 'Niu', 'Vaka', 'Fetui', 'Mata']
    },
    'Trinidad and Tobago': {
        'first': ['John', 'Michael', 'David', 'Samuel', 'Alicia', 'Maria', 'Sophia', 'Anna', 'Fatima', 'Elena'],
        'middle': ['Ramsingh', 'Mahabir', 'Deonarine', 'Bharath'],
        'last': ['Singh', 'Ramsingh', 'Bharath', 'Deonarine', 'Khan']
    },
    'Uganda': {
        'first': ['John', 'James', 'Peter', 'Paul', 'Mary', 'Sarah', 'Anna', 'Grace', 'Robert', 'David'],
        'middle': ['Kato', 'Moses', 'Sserwanga', 'Byaruhanga'],
        'last': ['Kisambira', 'Mugisha', 'Namugisha', 'Nsubuga', 'Kato']
    },
    'Ukraine': {
        'first': ['Oleksandr', 'Serhiy', 'Yulia', 'Irina', 'Viktor', 'Natalia', 'Andriy', 'Tetiana', 'Volodymyr', 'Ihor'],
        'middle': ['Petrov', 'Sydorenko', 'Kovalenko', 'Pavlenko'],
        'last': ['Shevchenko', 'Kovalenko', 'Melnyk', 'Tkachenko', 'Bondarenko']
    },
    'United Arab Emirates': {
        'first': ['Ahmed', 'Mohammed', 'Ali', 'Fatima', 'Aisha', 'Khalid', 'Hassan', 'Mariam', 'Sarah', 'Yasir'],
        'middle': ['Al-Mansoori', 'Al-Farsi', 'Al-Kaabi', 'Al-Rashed'],
        'last': ['Al-Nahyan', 'Al-Maktoum', 'Al-Qasimi', 'Al-Hamadi', 'Al-Jabri']
    },
    'United Kingdom': {
        'first': ['John', 'David', 'Michael', 'Sarah', 'Emma', 'James', 'Emily', 'Charlotte', 'William', 'Olivia'],
        'middle': ['Smith', 'Jones', 'Taylor', 'Brown'],
        'last': ['Smith', 'Jones', 'Taylor', 'Brown', 'Williams']
    },
    'United States': {
        'first': ['John', 'Michael', 'David', 'Emily', 'Sarah', 'James', 'Emma', 'Olivia', 'William', 'Isabella'],
        'middle': ['Smith', 'Johnson', 'Williams', 'Jones'],
        'last': ['Smith', 'Johnson', 'Williams', 'Jones', 'Brown']
    },
    'Vanuatu': {
        'first': ['John', 'Michael', 'Peter', 'James', 'Mary', 'Fatima', 'Anna', 'Grace', 'Robert', 'David'],
        'middle': ['Lini', 'Gau', 'Malo', 'Tahi'],
        'last': ['Lini', 'Gau', 'Malo', 'Tahi', 'Kau']
    },
    'Vatican City': {
        'first': ['Pope', 'Francis', 'John', 'Paul', 'Peter', 'Maria', 'Anna', 'Laura', 'Sofia', 'Claudia'],
        'middle': ['Vatican', 'Pius', 'Leo', 'Benedict'],
        'last': ['Vatican', 'Benedict', 'Pius', 'Leo', 'Francis']
    },
    'Venezuela': {
        'first': ['Juan', 'Luis', 'Pedro', 'Maria', 'Ana', 'Carlos', 'José', 'Isabel', 'Francisco', 'Sofia'],
        'middle': ['Gonzalez', 'Mendoza', 'Torres', 'Perez'],
        'last': ['Gonzalez', 'Mendoza', 'Torres', 'Perez', 'Ramos']
    },
    'Vietnam': {
        'first': ['Nguyen', 'Tran', 'Le', 'Pham', 'Hoang', 'Thi', 'Hong', 'Anh', 'Mai', 'Lan'],
        'middle': ['Van', 'Thi', 'Minh', 'Tuan'],
        'last': ['Nguyen', 'Tran', 'Le', 'Pham', 'Hoang']
    },
    'Wallis and Futuna': {
        'first': ['Mele', 'Sione', 'Tui', 'Siaosi', 'Fetu', 'Lini', 'Lisi', 'Talia', 'Niu', 'Kava'],
        'middle': ['Fale', 'Puna', 'Mau'],
        'last': ['Kaufusi', 'Tui', 'Maile', 'Fakaosilea', 'Latu']
    },
    'Western Sahara': {
        'first': ['Mohamed', 'Ahmed', 'Fatima', 'Aicha', 'Hassan', 'Said', 'Khadija', 'Mariam', 'Salah', 'Hawa'],
        'middle': ['El', 'Haddad', 'Ould', 'Ait'],
        'last': ['Ould', 'El', 'Haddad', 'Ait', 'Sidi']
    },
    'Yemen': {
        'first': ['Mohammed', 'Ahmed', 'Ali', 'Fatima', 'Aisha', 'Hassan', 'Mariam', 'Amira', 'Rania', 'Nadia'],
        'middle': ['Abdul', 'Saleh', 'Ali', 'Ahmed'],
        'last': ['Al-Hadi', 'Al-Saadi', 'Al-Sabri', 'Al-Junaid', 'Al-Harithi']
    },
    'Zambia': {
        'first': ['John', 'Michael', 'Peter', 'Mary', 'Josephine', 'Chanda', 'Musa', 'Doreen', 'Paul', 'Grace'],
        'middle': ['Mumba', 'Kabwe', 'Chirwa', 'Zulu'],
        'last': ['Ngoma', 'Chanda', 'Kabwe', 'Zulu', 'Mumba']
    },
    'Zimbabwe': {
        'first': ['John', 'Michael', 'Peter', 'Mary', 'Patience', 'Chipo', 'Tendai', 'Ruth', 'Patricia', 'Aaron'],
        'middle': ['Moyo', 'Dube', 'Chirwa', 'Ngwenya'],
        'last': ['Moyo', 'Dube', 'Chirwa', 'Mutsvangwa', 'Ngwenya']
    }
    # Tambahkan daftar nama dari negara lain di sini...
}

# Daftar semua negara
all_countries = list(names_data.keys())

def generate_name(country, include_middle_name=False):
    if country not in names_data:
        return "Data nama untuk negara ini belum tersedia."

    first_name = random.choice(names_data[country]['first'])
    last_name = random.choice(names_data[country]['last'])
    
    if include_middle_name:
        middle_name = random.choice(names_data[country]['middle'])
        full_name = f"{first_name} {middle_name} {last_name}"
    else:
        full_name = f"{first_name} {last_name}"
    
    return full_name

def on_generate():
    selected_country = country_var.get()
    include_middle_name = middle_name_var.get()
    name = generate_name(selected_country, include_middle_name)
    result_var.set(name)

# Membuat GUI
root = tk.Tk()
root.title("Nama Generator Berdasarkan Negara")

frame = ttk.Frame(root, padding="10")
frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

# Pilihan negara
ttk.Label(frame, text="Pilih Negara:").grid(column=0, row=0, sticky=tk.W)
country_var = tk.StringVar()
country_combobox = ttk.Combobox(frame, textvariable=country_var)
country_combobox['values'] = all_countries
country_combobox.grid(column=1, row=0, sticky=tk.W)
country_combobox.current(0)

# Pilihan nama tengah
middle_name_var = tk.BooleanVar()
ttk.Checkbutton(frame, text="Sertakan Nama Tengah", variable=middle_name_var).grid(column=0, row=1, sticky=tk.W)

# Tombol Generate
ttk.Button(frame, text="Generate", command=on_generate).grid(column=0, row=2, columnspan=2, pady=10)

# Hasil
result_var = tk.StringVar()
ttk.Label(frame, text="Nama yang Dihasilkan:").grid(column=0, row=3, sticky=tk.W)
ttk.Entry(frame, textvariable=result_var, width=50).grid(column=1, row=3, sticky=(tk.W, tk.E))

root.mainloop()
