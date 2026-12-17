# ❤️∞ ASCII Heart Infinity - Scarlet Heart with Woven Light

[English](#english) | [Русский](#russian)

---

<a name="english"></a>
## 🇬🇧 English

A mesmerizing fusion of a classic scarlet heart and an infinity symbol of pure white light woven through it. Watch as both shapes draw simultaneously, scarlet liquid fills the heart with a heartbeat pulse, white comets race along the infinity loop, and the whole composition bursts into a shower of sparks.

### ✨ Features

- **Classic Heart Curve** - Mathematical heart shape drawing with sparks
- **Infinity Symbol** - Lemniscate of Bernoulli in pure white
- **Simultaneous Drawing** - Both shapes sketch out at the same time
- **Liquid Fill** - Scarlet rises like liquid filling the heart
- **Heartbeat Pulse** - Synchronized lub-dub with size oscillation
- **Racing Comets** - Two white lights chase each other along infinity
- **Ripple Rings** - Concentric waves emanate from heart on every beat
- **Rising Embers** - Golden-red particles float upward continuously
- **Finale Burst** - Explosive shower of red and white sparks
- **Glow Wave** - Sweeping radial wave in the finale

### 🎥 Demo

Run the script to generate your animation and watch the heart and infinity intertwine!

### 🚀 Usage

```bash
python heartinf.py
```

The animation will display in a Pygame window with ASCII art rendered in real-time.

### 📦 Requirements

- Python 3.x
- numpy
- opencv-python
- pygame
- engine.py (included)

#### Install dependencies
```bash
pip install numpy opencv-python pygame
```

### 🎨 Technical Details

- **Resolution**: 90x44 character grid (720x704 pixels)
- **BPM**: 72 (heartbeat synchronization)
- **Rendering**: Real-time ASCII field composition with OpenCV polygon fill
- **Colors**: Scarlet red gradient + pure white

### ❤️ Animation Timeline

1. **Spark (0-4s)** - Heart and infinity draw simultaneously with trailing sparks
2. **Fill (4-11s)** - Scarlet fills heart like liquid, comets flow along infinity
3. **Pulse (11-18.8s)** - Heartbeat rhythm, rings, embers rise
4. **Finale (18.8-23.8s)** - Glow wave sweeps, explosive burst (loops)

### 💓 Heart Mathematics

The classic heart shape parametric equation:
```
x = 16 * sin³(θ)
y = 13*cos(θ) - 5*cos(2θ) - 2*cos(3θ) - cos(4θ)
θ ∈ [0, π]  (draws from tip to cleft)
```

**Features:**
- **260 points** along the curve
- **Mirrored** to create full heart
- **Drawing order**: From pointed tip upward to cleft
- **Scale**: 15 pixels per unit
- **Heartbeat**: ±5% size oscillation

### ∞ Infinity Mathematics

Lemniscate of Bernoulli:
```
r² = a² * cos(2θ)
Parametric form:
x = a * cos(t) / (1 + sin²(t))
y = a * sin(t) * cos(t) / (1 + sin²(t))
t ∈ [0, 2π]
```

**Features:**
- **640 points** for smooth curve
- **Figure-8 shape** with crossing at center
- **Half-width**: 330 pixels
- **Drawing order**: Starts at right, crosses center, loops back
- **Layering**: Lower strand dives under heart outline

### 🎭 Visual Effects

#### Scarlet Liquid Fill
- **Timing**: Starts at t=4.0s, completes over 4 seconds
- **Motion**: Rises from bottom tip to top cleft
- **Surface**: Wavy top edge with sine modulation
- **Shading**: Distance-based gradien t from center
- **Specular**: Bright highlight at upper-left
- **Noise**: Subtle grain for organic feel

#### White Comets
- **Count**: 2 (traveling opposite directions)
- **Speed**: Complete lap in 3.6 seconds
- **Trail**: Exponential fade behind head
- **Glow**: Large soft halo + bright core
- **Timing**: Start at t=3.4s, accelerate in finale

#### Heartbeat Pulse
- **Pattern**: Lub (main) + dub (echo at 30% offset)
- **Frequency**: 72 BPM
- **Visual**: Size expands 5%, outline brightens
- **Start**: t=8.0s (after fill completes)
- **Formula**: `exp(-9 * phase) + 0.55 * exp(-9 * (phase - 0.3))`

#### Ripple Rings
- **Trigger**: Every heartbeat
- **Count**: Up to 3 visible simultaneously
- **Expansion**: 115 pixels per second
- **Fade**: Over 1.9 seconds
- **Width**: Gaussian with 9px sigma
- **Color**: Scarlet matching heart

### 🌟 Particle Systems

#### Drawing Sparks
- **Count**: 120 total (30 per stroke × 4 strokes)
- **Lifetime**: 1.1 seconds
- **Motion**: Radial burst from stroke head
- **Speed**: 20-80 px/s
- **Gravity**: Falls with quadratic acceleration
- **Color**: Red for heart, white for infinity

#### Rising Embers
- **Count**: 36 continuous particles
- **Motion**: Rise 470px over full cycle, then loop
- **Drift**: Horizontal sine wave oscillation
- **Color**: Orange-red with random hue variation
- **Timing**: Starts at t=8.0s (with heartbeat)
- **Formula**: Sine-wave alpha for smooth fade in/out

#### Twinkling Stars
- **Count**: 26 on infinity path
- **Motion**: Oscillating brightness
- **Frequency**: 2-5 Hz per star
- **Characters**: `+` for bright, `*` for very bright
- **Placement**: Random offset from infinity curve

#### Faint Dust
- **Count**: 40 background particles
- **Motion**: Slow downward drift, loops at bottom
- **Brightness**: Very subtle (20% opacity)
- **Purpose**: Atmospheric depth

#### Finale Burst
- **Timing**: t=18.8s onward
- **Count**: 60 particles
- **Pattern**: Radial explosion from heart center
- **Mix**: Alternating red and white
- **Motion**: Parabolic arc upward
- **Fade**: Over 3.6 seconds

### 🎨 Color Palette

**Scarlet gradient:**
- Shadow: `(92, 4, 6)` RGB - Deep blood red
- Mid-dark: `(224, 22, 14)` RGB - Rich scarlet
- Mid-bright: `(255, 62, 36)` RGB - Bright red-orange
- Highlight: `(255, 150, 120)` RGB - Soft pink-orange

**White:**
- Pure: `(255, 255, 255)` RGB - Maximum brightness

**Embers:**
- Orange to yellow with random variation

### 💫 Advanced Techniques

#### Stroke Drawing Animation
```python
# Progress parameter 0→1
prog = smoothstep((t - start) / duration)
# Keep only drawn portion
drawn_points = curve_points[progress_values <= prog]
# Hot tip effect
heat = exp(-(prog - point_progress) * 9)
```

#### Inside/Outside Detection
```python
# Use OpenCV to test if cell is inside heart
cv2.fillPoly(mask, [heart_polygon], 1)
inside = mask[cell_positions] > 0
```

#### Layering Logic
```python
# White infinity dives under heart outline
under = (rim & lower_strand)
# Darken heart under white strand
lum *= (1 - 0.9 * smoothstep((36 - dist) / 16) * ~under)
```

#### Comet Trails
```python
# Two tails 180° apart on infinity loop
tail_1 = exp(-((phase + 0 - point) % 2π) / 0.8)
tail_2 = exp(-((phase + π - point) % 2π) / 0.8)
brightness = max(tail_1, tail_2)
```

### 🎬 Rendering Pipeline

1. **Calculate curves** - Heart and infinity point arrays
2. **Determine progress** - Which points are drawn
3. **Distance fields** - Nearest distance to curves
4. **Inside detection** - Which cells are in heart
5. **Liquid fill** - Rising scarlet with waves
6. **Outline rendering** - Bright rim on both shapes
7. **Infinity layering** - White over/under logic
8. **Ripple overlay** - Beat-synchronized rings
9. **Particle layer** - Soft glows and sparks
10. **Finale effects** - Wave and burst

### 📊 Statistics Display

The animation tracks:
- **Heart**: Drawing progress percentage
- **Infinity**: Drawing progress percentage  
- **Fill**: Liquid fill percentage
- **Laps**: Number of complete infinity loops by comets
- **BPM**: Heartbeat tempo (72)
- **Rings**: Number of visible ripple rings
- **Embers**: Count of rising ember particles
- **Sparks**: Count of drawing/burst sparks

### 🔬 Key Parameters

```python
K = 15.0          # Heart scale (pixels per unit)
HY = 6            # Heart vertical offset
A = 330           # Infinity half-width
IY = -34          # Infinity vertical offset
T0 = 0.4          # Drawing starts
DRAW = 3.2        # Drawing duration
T_FILL = 4.0      # Fill starts
T_BEAT = 8.0      # Heartbeat starts
T_FIN = 18.8      # Finale starts
BPM = 72          # Heartbeat tempo
```

### 📄 License

MIT License - Feel free to use and modify!

### ❤️ Made with Passion

Created with Python, numpy, OpenCV, pygame, and mathematical beauty! ∞

---

<a name="russian"></a>
## 🇷🇺 Русский

Завораживающее слияние классического алого сердца и символа бесконечности из чистого белого света, сплетённого через него. Наблюдайте, как обе формы рисуются одновременно, алая жидкость заполняет сердце с пульсацией биения, белые кометы мчатся по петле бесконечности, и вся композиция взрывается дождём искр.

### ✨ Особенности

- **Классическая кривая сердца** - Математическая форма сердца с искрами
- **Символ бесконечности** - Лемниската Бернулли чистого белого цвета
- **Одновременное рисование** - Обе формы набрасываются одновременно
- **Заполнение жидкостью** - Алое поднимается как жидкость, заполняя сердце
- **Пульс сердцебиения** - Синхронизированное "туп-туп" с осцилляцией размера
- **Мчащиеся кометы** - Два белых света гоняются друг за другом по бесконечности
- **Круги ряби** - Концентрические волны исходят от сердца на каждый удар
- **Поднимающиеся угольки** - Золотисто-красные частицы непрерывно плывут вверх
- **Финальный взрыв** - Взрывной ливень красных и белых искр
- **Волна свечения** - Скользящая радиальная волна в финале

### 🎥 Демо

Запустите скрипт и увидите переплетение сердца и бесконечности!

### 🚀 Использование

```bash
python heartinf.py
```

Анимация отобразится в окне Pygame с ASCII-артом в реальном времени.

### 📦 Требования

- Python 3.x
- numpy
- opencv-python
- pygame
- engine.py (включён)

#### Установка зависимостей
```bash
pip install numpy opencv-python pygame
```

### 🎨 Технические детали

- **Разрешение**: сетка 90x44 символов (720x704 пикселей)
- **BPM**: 72 (синхронизация сердцебиения)
- **Рендеринг**: ASCII-поле в реальном времени с заливкой полигонов OpenCV
- **Цвета**: Алый красный градиент + чистый белый

### ❤️ Временная шкала анимации

1. **Искра (0-4с)** - Сердце и бесконечность рисуются одновременно со следами искр
2. **Заполнение (4-11с)** - Алое заполняет сердце как жидкость, кометы текут по бесконечности
3. **Пульс (11-18.8с)** - Ритм сердцебиения, кольца, угольки поднимаются
4. **Финал (18.8-23.8с)** - Волна свечения проходит, взрывной выброс (зацикливается)

### 💓 Математика сердца

Классическое параметрическое уравнение сердца:
```
x = 16 * sin³(θ)
y = 13*cos(θ) - 5*cos(2θ) - 2*cos(3θ) - cos(4θ)
θ ∈ [0, π]  (рисуется от кончика до расщелины)
```

**Особенности:**
- **260 точек** вдоль кривой
- **Отзеркалено** для создания полного сердца
- **Порядок рисования**: От заострённого кончика вверх к расщелине
- **Масштаб**: 15 пикселей на единицу
- **Сердцебиение**: ±5% осцилляция размера

### ∞ Математика бесконечности

Лемниската Бернулли:
```
r² = a² * cos(2θ)
Параметрическая форма:
x = a * cos(t) / (1 + sin²(t))
y = a * sin(t) * cos(t) / (1 + sin²(t))
t ∈ [0, 2π]
```

**Особенности:**
- **640 точек** для плавной кривой
- **Форма восьмёрки** с пересечением в центре
- **Полуширина**: 330 пикселей
- **Порядок рисования**: Начинается справа, пересекает центр, возвращается
- **Наслоение**: Нижняя нить ныряет под контур сердца

### 📊 Отображение статистики

Анимация отслеживает:
- **Heart**: Процент прогресса рисования
- **Infinity**: Процент прогресса рисования
- **Fill**: Процент заполнения жидкостью
- **Laps**: Количество полных кругов бесконечности кометами
- **BPM**: Темп сердцебиения (72)
- **Rings**: Количество видимых колец ряби
- **Embers**: Количество поднимающихся угольков
- **Sparks**: Количество искр рисования/взрыва

### 📄 Лицензия

MIT License - используйте и изменяйте свободно!

### ❤️ Сделано со страстью

Создано с помощью Python, numpy, OpenCV, pygame и математической красоты! ∞

---

⭐ Если вам понравился этот проект, поставьте звезду! / If you like this project, give it a star!