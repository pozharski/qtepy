import os, sys
try:
  from PySide6.QtWidgets import (
                                QWidget,
                                QLabel,
                                QVBoxLayout,
                                QHBoxLayout,
                                QPushButton,
                                QComboBox,
                                QCheckBox,
                              )
except (ModuleNotFoundError, ImportError):
  print("PySide6 not found.  Do not invoke QT GUI methods.")

class LightWidget(QCheckBox):
  def __init__(self):
    super().__init__()
  def mouseReleaseEvent(self, e):
    pass
  def turnon(self):
    self.setChecked(True)
  def turnoff(self):
    self.setChecked(False)

class WidgetGroup:
  def __init__(self, widgets=None):
    self.widgets = {}
    if widgets is not None:
      self.add_widgets(widgets)
  def add_widget(self, widget):
    key = widget.objectName()
    if key in self.widgets.keys():
      if type(self.widgets[key]) is not list:
        self.widgets[key] = [self.widgets[key]]
      self.widgets[key].append(widget)
    else:
      self.widgets[key] = widget
  def add_widgets(self, widgets):
    for widget in widgets:
      self.add_widget(widget)
  def hide(self):
    for k,v in self.widgets.items():
      if type(v) is list:
        for w in v:
          w.hide()
      else:
        v.hide()
  def show(self):
    for k,v in self.widgets.items():
      if type(v) is list:
        for w in v:
          w.show()
      else:
        v.show()

class WidgetGroups:
  def __init__(self, groups=None):
    self.groups = {} if groups is None else groups
  def add_group(self, key, group):
    if type(group) == list:
      self.groups[key] = WidgetGroup(group)
    else:
      self.groups[key] = group
  def hide_group(self, key):
    if key in self.groups.keys():
      self.groups[key].hide()
  def show_group(self, key, only_one=False):
    if only_one:
      for k in self.groups.keys():
        if k == key:
          self.groups[k].show()
        else:
          self.groups[k].hide()
    elif key in self.groups.keys():
      self.groups[key].show()
  def hide_all(self):
    for g in self.groups.values():
      g.hide()
  def show_all():
    for g in self.groups.values():
      g.show()
  def toggle_groups(self, key2hide, key2show):
    self.hide_group(key2hide)
    self.show_group(key2show)
  def add_widget(self, widget):
    for group in self.groups.values():
      group.add_widget(widget)


class qtepyTab(QWidget):
  def __init__(self, *args, **kwargs):
    super().__init__(*args, **kwargs)
    self.button, self.light, self.box, self.label, self.bcouleur = {}, {}, {}, {}, {}
    self.spinbox, self.checkbox = {}, {}
    self.wg = WidgetGroups()
    # ~ self.mainWindow = findMainWindow()

  def __insert_light_(self, label, layout):
    lightw = LightWidget()
    self.light[label] = lightw
    layout.addWidget(lightw)

  def AddButton(self, layout, label='Push Me!', add_light=False, hide=False, eventer=None):
    if type(label) == tuple:
      key, label = label
    else:
      key = label
    button = QPushButton(label)
    button.setObjectName(key)
    if eventer is None:
      button.clicked.connect(self.process_event)
    else:
      button.clicked.connect(eventer)
    if add_light:
      light_layout = QHBoxLayout()
      if add_light == 'left':
        self.__insert_light_(key, light_layout, button.height())
      light_layout.addWidget(button)
      if add_light == 'right':
        self.__insert_light_(key, light_layout, button.height())
      # ~ light_layout.addStretch()
      layout.addLayout(light_layout)
    else:
      layout.addWidget(button)
    if key in self.button.keys():
      if type(self.button[key]) is not list:
        self.button[key] = [self.button[key]]
      self.button[key].append(button)
    else:
      self.button[key] = button
    button.setVisible(not hide)
    if add_light:
      self.light[key].setVisible(not hide)

  def get_button(self, key, bindex=0):
    if key in self.button.keys():
      if type(self.button[key]) is not list:
        return self.button[key]
      else:
        return self.button[key][bindex]
    return None

  def GetButtonColor(self, key, bindex=0):
    button = self.get_button(key, bindex=bindex)
    if button:
      return button.palette().button().color().name()
    return None

  def SetButtonColor(self, key, bindex=0, bcouleur='gray'):
    button = self.get_button(key, bindex=bindex)
    if button:
      button.setStyleSheet("background-color: "+bcouleur)

  def AddButtons(self, layout, labels, add_light=False, hide=False):
    for label in labels:
      self.AddButton(layout, label, add_light=add_light, hide=hide)

  def MakeButtonGroup(self, name, keys):
    self.wg.add_group(name, [self.button[k] for k in keys])

  def AddGroupWidget(self, widget):
    self.wg.add_widget(widget)

  def button_hide(self, label):
    self.button[label].hide()
    if label in self.light:
      self.light[label].hide()

  def button_show(self, label):
    self.button[label].show()
    if label in self.light:
      self.light[label].show()

  def buttons_show(self, labels):
    for label in labels:
      self.button_show(label)

  def buttons_hide(self, labels):
    for label in labels:
      self.button_hide(label)

  def light_on(self, key):
    if key in self.light.keys():
      self.light[key].turnon()

  def light_off(self, key):
    if key in self.light.keys():
      self.light[key].turnoff()

  def light_toggle(self, key):
    if key in self.light.keys():
      self.light[key].toggle()

  def light_set(self, key, state):
    if key in self.light.keys():
      self.light[key].setChecked(state)

  def checkbox_hide(self, label):
    self.checkbox[label].hide()

  def checkbox_show(self, label):
    self.checkbox[label].show()

  def AddDoubleSpinBox(self, layout, label, rulimits, name=None, decimals=2, accelerated=False, readonly=False, ktracking=False, eventer=None):
    return self.AddSpinBox(layout, label, rulimits, name=name, isDouble=True, decimals=decimals, accelerated=accelerated, readonly=readonly, ktracking=ktracking, eventer=eventer)

  def AddSpinBox(self, layout, label, rulimits, name=None, isDouble=False, decimals=2, accelerated=False, readonly=False, ktracking=False, eventer=None):
    laybox = QHBoxLayout()
    laybox.addWidget(QLabel(label))
    sbox = QDoubleSpinBox() if isDouble else QSpinBox()
    sbox.setRange(rulimits[0],rulimits[1])
    sbox.setSingleStep(rulimits[2])
    if isDouble:
      sbox.setDecimals(decimals)
    sbox.setAccelerated(accelerated)
    sbox.setReadOnly(readonly)
    sbox.setKeyboardTracking(ktracking)
    laybox.addWidget(sbox)
    layout.addLayout(laybox)
    name = label if name is None else name
    if name in self.spinbox.keys():
      if type(self.spinbox[name]) is not list:
        self.spinbox[name] = [self.spinbox[name]]
      self.spinbox[name].append(sbox)
    else:
      self.spinbox[name] = sbox
    if eventer is not None:
      if eventer == 'standard':
        sbox.setObjectName(label)
        sbox.valueChanged.connect(self.process_event)
      else:
        sbox.valueChanged.connect(eventer)

  def AddCheckBox(self, layout, label, name=None, hide=False, eventer=None, ):
    cbox = QCheckBox(label)
    layout.addWidget(cbox)
    name = label if name is None else name
    if name in self.checkbox.keys():
      if type(self.checkbox[name]) is not list:
        self.checkbox[name] = [self.checkbox[name]]
      self.checkbox[name].append(cbox)
    else:
      self.checkbox[name] = cbox
    if eventer is not None:
      if eventer == 'standard':
        cbox.setObjectName(label)
        cbox.stateChanged.connect(self.process_event)
      else:
        cbox.stateChanged.connect(eventer)
    cbox.setVisible(not hide)

  def AddComboBox(self, layout, label, items=None, eventer=None):
    box = QComboBox()
    box.addItems([] if items is None else items)
    box.setObjectName(label)
    if eventer is None:
      box.currentTextChanged.connect(self.process_event)
    else:
      box.currentTextChanged.connect(eventer)
    laybox = QHBoxLayout()
    laybox.addWidget(QLabel(label))
    laybox.addWidget(box)
    layout.addLayout(laybox)
    if label in self.box.keys():
      if type(self.box[label]) is not list:
        self.box[label] = [self.box[label]]
      self.box[label].append(box)
    else:
      self.box[label] = box

  def AddComboBoxes(self, layout, labelitems):
    for k,v in labelitems.items():
      self.AddComboBox(layout, k, v)

  def AddLabel(self, layout, name=None, labelText=""):
    label = QLabel(labelText)
    layout.addWidget(label)
    if name is not None:
      if name in self.label.keys():
        if type(self.label[name]) is not list:
          self.label[name] = [self.label[name]]
        self.label[name].append(label)
      else:
        self.label[name] = label

  def AddLabels(self, layout, names_texts):
    for n,t in names_texts:
      self.AddLabel(layout, name=n, labelText=t)

  def UpdateLabel(self, name, value, index=None):
    if name in self.label.keys():
      if type(self.label[name]) is not list:
        self.label[name].setText(value)
      else:
        if index is None:
          for label in self.label[name]:
            label.setText(value)
        else:
          try:
            self.label[name][index].setText(value)
          except IndexError:
            print("Blocked attempt to set value to non-existing label")

  def ComboBoxSelect(self, label, value):
    if type(value) is int:
      self.box[label].setCurrentIndex(value)
    else:
      self.box[label].setCurrentText(value)

  def SetSpinBox(self, label, value):
    self.spinbox[label].setValue(value)

  def get_event_datum(self):
    return (self.sender().objectName().split('_____')+[None])[:2]

  def process_event(self, *args, **kwds):
    action, datum = self.get_event_datum()
