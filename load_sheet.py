import customtkinter as CTk
import CTkToolTip as CTkTT
from PIL import Image

class spells_frame(CTk.CTkFrame):
    def __init__(self, master, char_stats, caster_stats, proficiency_bonus, caster_level, prepared_spells, char_level):
        super().__init__(master)

class inventory_frame(CTk.CTkFrame):
    def __init__(self, master, char_stats, equipment):
        super().__init__(master)

class money_frame(CTk.CTkFrame):
    def __init__(self, master, money):
        super().__init__(master)

class other_abilities(CTk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)

class class_abilities(CTk.CTkFrame):
    def __init__(self, master, char_level, char_class, class_level):
        super().__init__(master)

class feats_frame(CTk.CTkFrame):
    def __init__(self, master, feats):
        super().__init__(master)

class stat_frame(CTk.CTkFrame):
    def __init__(self, master, char_stats, save_proficencies, skills):
        super().__init__(master)

        self.str_label(self, text = "Str: ")
        self.str_label.grid(row = 0, column = 0, sticky = "e")
        self.str_save_label(self, text = "Str Save")
        self.str_save_prof(self, text = "Placeholder text, replace with image")
        self.athletics_label(self, text = "Athletics: ")
        self.athletics_save_prof(self, text = "Placeholder text, replace with image")

        self.dex_label(self, text = "Dex: ")
        self.dex_save_label(self, text = "Dex Save")
        self.dex_save_prof(self, text = "Placeholder text, replace with image")
        self.acrobatics_label(self, text = "Acrobatics ")
        self.acrobatics_prof(self, text = "Placeholder text, replace with image")
        self.sleightoh_label(self, text = "Sleight of Hand ")
        self.sleightoh_prof(self, text = "Placeholder text, replace with image")
        self.stealth_label(self, text = "Stealth ")
        self.stealth_prof(self, text = "Placeholder text, replace with image")

        self.con_label(self, text = "Con: ")
        self.con_save_label(self, text = "Con Save")
        self.con_save_prof(self, text = "Placeholder text, replace with image")

        self.int_label(self, text = "Int: ")
        self.int_save_label(self, text = "Int Save")
        self.int_save_prof(self, text = "Placeholder text, replace with image")
        self.arcana_label(self, text = "Arcana ")
        self.arcana_prof(self, text = "Placeholder text, replace with image")
        self.history_label(self, text = "History ")
        self.history_prof(self, text = "Placeholder text, replace with image")
        self.investigation_label(self, text = "Investigation")
        self.investigation_prof(self, text = "Placeholder text, replace with image")
        self.nature_label(self, text = "Nature")
        self.nature_prof(self, text = "Placeholder text, replace with image")
        self.religion_label(self, text = "Religion")
        self.religion_prof(self, text = "Placeholder text, replace with image")

        self.wis_label(self, text = "Wis: ")
        self.wis_save_label(self, text = "Wis Save")
        self.wis_save_prof(self, text = "Placeholder text, replace with image")
        self.animalh_label(self, text = "Animal Handling ")
        self.animalh_prof(self, text = "Placeholder text, replace with image")
        self.medicine_label(self, text = "Medicine")
        self.medicine_prof(self, text = "Placeholder text, replace with image")
        self.perception_label(self, text = "Perception")
        self.perception_prof(self, text = "Placeholder text, replace with image")
        self.survival_label(self, text = "Survival")
        self.survival_prof(self, text = "Placeholder text, replace with image")

        self.cha_label(self, text = "Cha: ")
        self.cha_save_label(self, text = "Cha Save")
        self.cha_save_prof(self, text = "Placeholder text, replace with image")
        self.deception_label(self, text = "Deception ")
        self.deception_prof(self, text = "Placeholder text, replace with image")
        self.intimidation_label(self, text = "Intimidation")
        self.intimidation_prof(self, text = "Placeholder text, replace with image")
        self.performance_label(self, text = "Performance ")
        self.performance_prof(self, text = "Placeholder text, replace with image")
        self.persuasion_label(self, text = "Persuasion ")
        self.persuasion_prof(self, text = "Placeholder text, replace with image")

class class_frame(CTk.CTkFrame):
    def __init__(self, master, char_class, char_subclass, species, class_level, background, char_name, play_name):
        super().__init__(master)

        self.char_name_label = CTk.CTkLabel(self, text = f"Character: {char_name}")
        self.char_name_label.grid(row = 0, column = 0, padx = (10, 0), sticky = "w")
        self.play_name_label = CTk.CTkLabel(self, text = f"Player: {play_name}")
        self.play_name_label.grid(row = 0, column = 2, padx = (10, 0), sticky = "w")
        self.class_placeholder = CTk.CTkLabel(self, text = "If you can see this, more work needs done.")
        self.class_placeholder.grid(row = 1, column = 0, padx = (10, 10), sticky = "w")
        self.species = CTk.CTkLabel(self, text = f"{species} - {background}")
        self.species.grid(row = 2, column = 0, padx = (10, 10), sticky = "w")

class system_frame(CTk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)

        self.save_char = None
        self.load_char = None

class char_sheet(CTk.CTkToplevel):
    def __init__(self, character):
        super().__init__()

        self.title(character["char_name"])
        self.geometry("500x100+100+100")
        self.attributes("-topmost", True)

        self.player_name = character["player_name"]
        self.char_name = character["char_name"]
        self.char_class = None
        self.char_subclass = None
        self.species = character["species"]
        self.size = character["char_size"]
        self.background = character["background"]
        self.char_level = 0
        self.experience = character["xp"]
        self.class_level = []
        self.max_hp = character["max_hp"]
        self.current_hp = character["current_hp"]
        self.temp_hp = 0
        self.hit_dice = ["1d12"]
        self.proficiency_bonus = 2
        self.save_proficencies = character["save_prof"]
        self.char_stats = character["stats"]
        self.skills = character["skills"]
        self.feats = character["feats"]
        self.caster_stats = ["wis"]
        self.caster_level = 1
        self.prepared_spells = []
        self.equipment = []
        self.heroic_insp = True

        self.class_frame = class_frame(self, self.char_class, self.char_subclass, self.species, self.class_level, self.background, self.char_name, self.player_name)
        self.class_frame.pack(side = "top")


    def process_class(self, char_classes):
        for i in char_classes:
            print(i)
        