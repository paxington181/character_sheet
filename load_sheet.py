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
        self..grid(row = , column = , sticky = "")
        self.str_save_prof(self, text = "Placeholder text, replace with image")
        self..grid(row = , column = , sticky = "")
        self.athletics_label(self, text = "Athletics: ")
        self..grid(row = , column = , sticky = "")
        self.athletics_save_prof(self, text = "Placeholder text, replace with image")
        self..grid(row = , column = , sticky = "")

        self.dex_label(self, text = "Dex: ")
        self..grid(row = , column = , sticky = "")
        self.dex_save_label(self, text = "Dex Save")
        self..grid(row = , column = , sticky = "")
        self.dex_save_prof(self, text = "Placeholder text, replace with image")
        self..grid(row = , column = , sticky = "")
        self.acrobatics_label(self, text = "Acrobatics ")
        self..grid(row = , column = , sticky = "")
        self.acrobatics_prof(self, text = "Placeholder text, replace with image")
        self..grid(row = , column = , sticky = "")
        self.sleightoh_label(self, text = "Sleight of Hand ")
        self..grid(row = , column = , sticky = "")
        self.sleightoh_prof(self, text = "Placeholder text, replace with image")
        self..grid(row = , column = , sticky = "")
        self.stealth_label(self, text = "Stealth ")
        self..grid(row = , column = , sticky = "")
        self.stealth_prof(self, text = "Placeholder text, replace with image")
        self..grid(row = , column = , sticky = "")

        self.con_label(self, text = "Con: ")
        self..grid(row = , column = , sticky = "")
        self.con_save_label(self, text = "Con Save")
        self..grid(row = , column = , sticky = "")
        self.con_save_prof(self, text = "Placeholder text, replace with image")
        self..grid(row = , column = , sticky = "")

        self.int_label(self, text = "Int: ")
        self..grid(row = , column = , sticky = "")
        self.int_save_label(self, text = "Int Save")
        self..grid(row = , column = , sticky = "")
        self.int_save_prof(self, text = "Placeholder text, replace with image")
        self..grid(row = , column = , sticky = "")
        self.arcana_label(self, text = "Arcana ")
        self..grid(row = , column = , sticky = "")
        self.arcana_prof(self, text = "Placeholder text, replace with image")
        self..grid(row = , column = , sticky = "")
        self.history_label(self, text = "History ")
        self..grid(row = , column = , sticky = "")
        self.history_prof(self, text = "Placeholder text, replace with image")
        self..grid(row = , column = , sticky = "")
        self.investigation_label(self, text = "Investigation")
        self..grid(row = , column = , sticky = "")
        self.investigation_prof(self, text = "Placeholder text, replace with image")
        self..grid(row = , column = , sticky = "")
        self.nature_label(self, text = "Nature")
        self..grid(row = , column = , sticky = "")
        self.nature_prof(self, text = "Placeholder text, replace with image")
        self..grid(row = , column = , sticky = "")
        self.religion_label(self, text = "Religion")
        self..grid(row = , column = , sticky = "")
        self.religion_prof(self, text = "Placeholder text, replace with image")
        self..grid(row = , column = , sticky = "")

        self.wis_label(self, text = "Wis: ")
        self..grid(row = , column = , sticky = "")
        self.wis_save_label(self, text = "Wis Save")
        self..grid(row = , column = , sticky = "")
        self.wis_save_prof(self, text = "Placeholder text, replace with image")
        self..grid(row = , column = , sticky = "")
        self.animalh_label(self, text = "Animal Handling ")
        self..grid(row = , column = , sticky = "")
        self.animalh_prof(self, text = "Placeholder text, replace with image")
        self..grid(row = , column = , sticky = "")
        self.medicine_label(self, text = "Medicine")
        self..grid(row = , column = , sticky = "")
        self.medicine_prof(self, text = "Placeholder text, replace with image")
        self..grid(row = , column = , sticky = "")
        self.perception_label(self, text = "Perception")
        self..grid(row = , column = , sticky = "")
        self.perception_prof(self, text = "Placeholder text, replace with image")
        self..grid(row = , column = , sticky = "")
        self.survival_label(self, text = "Survival")
        self..grid(row = , column = , sticky = "")
        self.survival_prof(self, text = "Placeholder text, replace with image")
        self..grid(row = , column = , sticky = "")

        self.cha_label(self, text = "Cha: ")
        self..grid(row = , column = , sticky = "")
        self.cha_save_label(self, text = "Cha Save")
        self..grid(row = , column = , sticky = "")
        self.cha_save_prof(self, text = "Placeholder text, replace with image")
        self..grid(row = , column = , sticky = "")
        self.deception_label(self, text = "Deception ")
        self..grid(row = , column = , sticky = "")
        self.deception_prof(self, text = "Placeholder text, replace with image")
        self..grid(row = , column = , sticky = "")
        self.intimidation_label(self, text = "Intimidation")
        self..grid(row = , column = , sticky = "")
        self.intimidation_prof(self, text = "Placeholder text, replace with image")
        self..grid(row = , column = , sticky = "")
        self.performance_label(self, text = "Performance ")
        self..grid(row = , column = , sticky = "")
        self.performance_prof(self, text = "Placeholder text, replace with image")
        self..grid(row = , column = , sticky = "")
        self.persuasion_label(self, text = "Persuasion ")
        self..grid(row = , column = , sticky = "")
        self.persuasion_prof(self, text = "Placeholder text, replace with image")
        self..grid(row = , column = , sticky = "")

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
        