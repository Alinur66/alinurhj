import subprocess

def get_changed_files():
    """
    Репозиторийдегі өзгерістерді анықтайтын функция.
    git status --short командасын орындайды және нәтижесін шығарады.
    """
    try:
        result = subprocess.run(["git", "status", "--short"], capture_output=True, text=True)
        if result.returncode != 0:
            print("⚠️ Git командасын орындау кезінде қате пайда болды.")
            print(result.stderr)
            return

        output = result.stdout.strip()
        if not output:
            print("✅ Репозиторийде ешқандай өзгеріс жоқ.")
            return

        print("🧩 Өзгерген файлдар тізімі:\n")

        lines = output.split("\n")
        for line in lines:
            status = line[:2].strip()
            filename = line[3:].strip()

            if status == "M":
                print(f"🟡 Өзгертілген файл: {filename}")
            elif status == "A":
                print(f"🟢 Жаңа файл: {filename}")
            elif status == "D":
                print(f"🔴 Жойылған файл: {filename}")
            elif status == "??":
                print(f"🆕 Бақылауға алынбаған файл: {filename}")
            else:
                print(f"📁 Басқа өзгеріс ({status}): {filename}")

    except FileNotFoundError:
        print("❌ Git табылмады. Алдымен Git орнатылғанын тексеріңіз.")
    except Exception as e:
        print(f"Қате орын алды: {e}")

if __name__ == "__main__":
    print("🔍 Репозиторий күйін тексеру басталды...\n")
    get_changed_files()
