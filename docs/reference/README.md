# Référence du core

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la documentation](../README.md)

Cette référence décrit les 282 classes du core, puis ses 9202 events et erreurs. Les descriptions viennent directement du code : elles sont donc en anglais.

Pour comprendre une partie avant d'en lire tous les détails, commence par les [pages du core](../README.md).

## Classes

| Page | Classes |
| --- | --- |
| [Classes de base](classes/base.md) | [`MainClass`](classes/base.md#mainclass), [`ClassRegistry`](classes/base.md#classregistry), [`Tool`](classes/base.md#tool) |
| [Les bus](classes/bus.md) | [`Bus`](classes/bus.md#bus), [`BusManager`](classes/bus.md#busmanager), [`BusSubscriber`](classes/bus.md#bussubscriber), [`EventBus`](classes/bus.md#eventbus), [`NetworkEventBus`](classes/bus.md#networkeventbus) |
| [Personnes](classes/personnes.md) | [`Person`](classes/personnes.md#person), [`PersonAuthorization`](classes/personnes.md#personauthorization), [`PersonPreference`](classes/personnes.md#personpreference), [`PersonElementManager`](classes/personnes.md#personelementmanager), [`PersonTool`](classes/personnes.md#persontool), [`PersonAuthorizationManager`](classes/personnes.md#personauthorizationmanager), [`PersonManager`](classes/personnes.md#personmanager), [`PersonPreferenceManager`](classes/personnes.md#personpreferencemanager) |
| [Utilisateurs et mots de passe](classes/utilisateurs.md) | [`User`](classes/utilisateurs.md#user), [`UserConsole`](classes/utilisateurs.md#userconsole), [`UserIdentifier`](classes/utilisateurs.md#useridentifier), [`UserRight`](classes/utilisateurs.md#userright), [`UserServer`](classes/utilisateurs.md#userserver), [`UserSession`](classes/utilisateurs.md#usersession), [`UserStorage`](classes/utilisateurs.md#userstorage), [`EncryptedUserStorage`](classes/utilisateurs.md#encrypteduserstorage), [`Invited`](classes/utilisateurs.md#invited), [`PasswordTool`](classes/utilisateurs.md#passwordtool), [`SuperUser`](classes/utilisateurs.md#superuser), [`UserClient`](classes/utilisateurs.md#userclient), [`UserManager`](classes/utilisateurs.md#usermanager), [`UserRightManager`](classes/utilisateurs.md#userrightmanager), [`UserTool`](classes/utilisateurs.md#usertool), [`Admin`](classes/utilisateurs.md#admin) |
| [Interfaces d'un système](classes/interfaces.md) | [`Interface`](classes/interfaces.md#interface), [`InterfacePages`](classes/interfaces.md#interfacepages), [`Shortcut`](classes/interfaces.md#shortcut), [`GraphicInterface`](classes/interfaces.md#graphicinterface), [`PersonPages`](classes/interfaces.md#personpages), [`ShortcutManager`](classes/interfaces.md#shortcutmanager), [`WebInterface`](classes/interfaces.md#webinterface), [`GraphicInterfaceApplication`](classes/interfaces.md#graphicinterfaceapplication), [`InterfaceMonitor`](classes/interfaces.md#interfacemonitor) |
| [Applications](classes/applications.md) | [`Application`](classes/applications.md#application), [`WebServer`](classes/applications.md#webserver), [`WebWindow`](classes/applications.md#webwindow), [`WidgetLink`](classes/applications.md#widgetlink), [`ApplicationTool`](classes/applications.md#applicationtool), [`GraphicApplication`](classes/applications.md#graphicapplication), [`WebApplication`](classes/applications.md#webapplication), [`WebTool`](classes/applications.md#webtool), [`WidgetClient`](classes/applications.md#widgetclient), [`WidgetServer`](classes/applications.md#widgetserver), [`ApplicationProcess`](classes/applications.md#applicationprocess) |
| [Mods](classes/mods.md) | [`Mod`](classes/mods.md#mod), [`ModManager`](classes/mods.md#modmanager), [`ModTool`](classes/mods.md#modtool) |
| [Sécurité et chiffrement](classes/securite.md) | [`SecretKey`](classes/securite.md#secretkey), [`EncryptionTool`](classes/securite.md#encryptiontool), [`SecretKeyFile`](classes/securite.md#secretkeyfile), [`SecretKeyTool`](classes/securite.md#secretkeytool) |
| [Outils des fichiers et des dossiers](classes/outils-fichiers.md) | [`FileTool`](classes/outils-fichiers.md#filetool), [`FolderTool`](classes/outils-fichiers.md#foldertool), [`BytesFileTool`](classes/outils-fichiers.md#bytesfiletool), [`EncryptedFileTool`](classes/outils-fichiers.md#encryptedfiletool), [`JsonFileTool`](classes/outils-fichiers.md#jsonfiletool), [`LogFileTool`](classes/outils-fichiers.md#logfiletool), [`BytesLogFileTool`](classes/outils-fichiers.md#byteslogfiletool), [`EncryptedLogFileTool`](classes/outils-fichiers.md#encryptedlogfiletool), [`JsonLogFileTool`](classes/outils-fichiers.md#jsonlogfiletool) |
| [Fichiers et dossiers](classes/fichiers.md) | [`File`](classes/fichiers.md#file), [`Folder`](classes/fichiers.md#folder), [`BytesFile`](classes/fichiers.md#bytesfile), [`ConfigFile`](classes/fichiers.md#configfile), [`EncryptedFile`](classes/fichiers.md#encryptedfile), [`JsonFile`](classes/fichiers.md#jsonfile), [`LogFile`](classes/fichiers.md#logfile), [`BytesConfigFile`](classes/fichiers.md#bytesconfigfile), [`BytesLogFile`](classes/fichiers.md#byteslogfile), [`EncryptedConfigFile`](classes/fichiers.md#encryptedconfigfile), [`EncryptedLogFile`](classes/fichiers.md#encryptedlogfile), [`JsonConfigFile`](classes/fichiers.md#jsonconfigfile), [`JsonLogFile`](classes/fichiers.md#jsonlogfile) |
| [Temps et tâches programmées](classes/temps.md) | [`ProgrammedTask`](classes/temps.md#programmedtask), [`ProgrammedTaskManager`](classes/temps.md#programmedtaskmanager), [`DailyProgrammedTask`](classes/temps.md#dailyprogrammedtask), [`IntervalProgrammedTask`](classes/temps.md#intervalprogrammedtask), [`ProgrammedTaskTool`](classes/temps.md#programmedtasktool), [`TimeTool`](classes/temps.md#timetool) |
| [Système](classes/systeme.md) | [`System`](classes/systeme.md#system), [`SystemComponent`](classes/systeme.md#systemcomponent), [`MainSystem`](classes/systeme.md#mainsystem), [`MainSystemComponent`](classes/systeme.md#mainsystemcomponent), [`OperatingSystem`](classes/systeme.md#operatingsystem), [`OperatingSystemTool`](classes/systeme.md#operatingsystemtool), [`Processor`](classes/systeme.md#processor), [`ProcessorTool`](classes/systeme.md#processortool), [`RamTool`](classes/systeme.md#ramtool), [`SystemStockageTool`](classes/systeme.md#systemstockagetool), [`SystemTool`](classes/systeme.md#systemtool), [`SystemStockage`](classes/systeme.md#systemstockage), [`MainOperatingSystem`](classes/systeme.md#mainoperatingsystem), [`MainProcessor`](classes/systeme.md#mainprocessor), [`Ram`](classes/systeme.md#ram), [`MainSystemStockage`](classes/systeme.md#mainsystemstockage), [`MainRam`](classes/systeme.md#mainram) |
| [Programmes](classes/programmes.md) | [`Process`](classes/programmes.md#process), [`ExternalProcess`](classes/programmes.md#externalprocess), [`ProcessTool`](classes/programmes.md#processtool), [`SennaProcess`](classes/programmes.md#sennaprocess), [`MainProcess`](classes/programmes.md#mainprocess) |
| [Historique des mesures](classes/historique.md) | [`MeasureHistory`](classes/historique.md#measurehistory), [`MeasureHistoryManager`](classes/historique.md#measurehistorymanager), [`MeasureHistoryStorage`](classes/historique.md#measurehistorystorage), [`MeasureHistoryTool`](classes/historique.md#measurehistorytool) |
| [Notifications](classes/notifications.md) | [`Notification`](classes/notifications.md#notification), [`NotificationManager`](classes/notifications.md#notificationmanager), [`NotificationTool`](classes/notifications.md#notificationtool) |
| [Notes et minuteurs](classes/notes-et-minuteurs.md) | [`Note`](classes/notes-et-minuteurs.md#note), [`Timer`](classes/notes-et-minuteurs.md#timer), [`SharedElementManager`](classes/notes-et-minuteurs.md#sharedelementmanager), [`NoteManager`](classes/notes-et-minuteurs.md#notemanager), [`TimerManager`](classes/notes-et-minuteurs.md#timermanager) |
| [Mode enfant](classes/mode-enfant.md) | [`ChildMode`](classes/mode-enfant.md#childmode), [`ChildModeManager`](classes/mode-enfant.md#childmodemanager) |
| [Sauvegardes](classes/sauvegardes.md) | [`Backup`](classes/sauvegardes.md#backup), [`BackupManager`](classes/sauvegardes.md#backupmanager) |
| [Scénarios](classes/scenarios.md) | [`Scenario`](classes/scenarios.md#scenario), [`ScenarioAction`](classes/scenarios.md#scenarioaction), [`ScenarioCondition`](classes/scenarios.md#scenariocondition), [`ScenarioTrigger`](classes/scenarios.md#scenariotrigger), [`LaunchScenarioAction`](classes/scenarios.md#launchscenarioaction), [`NotificationScenarioAction`](classes/scenarios.md#notificationscenarioaction), [`ProgrammedTaskScenarioTrigger`](classes/scenarios.md#programmedtaskscenariotrigger), [`ScenarioManager`](classes/scenarios.md#scenariomanager), [`ScenarioTool`](classes/scenarios.md#scenariotool), [`TimeScenarioCondition`](classes/scenarios.md#timescenariocondition), [`WaitScenarioAction`](classes/scenarios.md#waitscenarioaction) |
| [Domotique : domicile et appareils](classes/domotique.md) | [`Domicile`](classes/domotique.md#domicile), [`ElementManager`](classes/domotique.md#elementmanager), [`ElementStorage`](classes/domotique.md#elementstorage), [`HomeAutomationDevice`](classes/domotique.md#homeautomationdevice), [`HomeAutomationDeviceValue`](classes/domotique.md#homeautomationdevicevalue), [`Place`](classes/domotique.md#place), [`Protocol`](classes/domotique.md#protocol), [`ProtocolDevice`](classes/domotique.md#protocoldevice), [`ControllableDevice`](classes/domotique.md#controllabledevice), [`DeviceScenarioAction`](classes/domotique.md#devicescenarioaction), [`DeviceScenarioCondition`](classes/domotique.md#devicescenariocondition), [`DeviceScenarioTrigger`](classes/domotique.md#devicescenariotrigger), [`DomicileTool`](classes/domotique.md#domiciletool), [`EncryptedElementStorage`](classes/domotique.md#encryptedelementstorage), [`Exterior`](classes/domotique.md#exterior), [`FolderElementStorage`](classes/domotique.md#folderelementstorage), [`HomeAutomationDeviceBooleanValue`](classes/domotique.md#homeautomationdevicebooleanvalue), [`HomeAutomationDeviceChoiceValue`](classes/domotique.md#homeautomationdevicechoicevalue), [`HomeAutomationDeviceColorValue`](classes/domotique.md#homeautomationdevicecolorvalue), [`HomeAutomationDeviceNumberValue`](classes/domotique.md#homeautomationdevicenumbervalue), [`HomeAutomationDeviceTextValue`](classes/domotique.md#homeautomationdevicetextvalue), [`HomeAutomationDeviceTool`](classes/domotique.md#homeautomationdevicetool), [`HomeAutomationManager`](classes/domotique.md#homeautomationmanager), [`MultiDevice`](classes/domotique.md#multidevice), [`PlaceScenarioCondition`](classes/domotique.md#placescenariocondition), [`PlaceScenarioTrigger`](classes/domotique.md#placescenariotrigger), [`PlaceTool`](classes/domotique.md#placetool), [`Room`](classes/domotique.md#room), [`Sensor`](classes/domotique.md#sensor), [`ZwaveDevice`](classes/domotique.md#zwavedevice), [`BinarySensor`](classes/domotique.md#binarysensor), [`ButtonController`](classes/domotique.md#buttoncontroller), [`CoverController`](classes/domotique.md#covercontroller), [`DeviceScenarioTool`](classes/domotique.md#devicescenariotool), [`DomicileManager`](classes/domotique.md#domicilemanager), [`HomeAutomationDeviceManager`](classes/domotique.md#homeautomationdevicemanager), [`LockController`](classes/domotique.md#lockcontroller), [`MeasureSensor`](classes/domotique.md#measuresensor), [`OnOffControllableDevice`](classes/domotique.md#onoffcontrollabledevice), [`ProtocolManager`](classes/domotique.md#protocolmanager), [`ThermostatController`](classes/domotique.md#thermostatcontroller), [`ValveController`](classes/domotique.md#valvecontroller), [`LightController`](classes/domotique.md#lightcontroller), [`MultiSensor`](classes/domotique.md#multisensor), [`RemoteController`](classes/domotique.md#remotecontroller), [`SirenController`](classes/domotique.md#sirencontroller), [`Switch`](classes/domotique.md#switch), [`LedStrip`](classes/domotique.md#ledstrip), [`LightBulb`](classes/domotique.md#lightbulb), [`Plug`](classes/domotique.md#plug), [`Relay`](classes/domotique.md#relay), [`RgbLightController`](classes/domotique.md#rgblightcontroller), [`RgbLedStrip`](classes/domotique.md#rgbledstrip), [`RgbLightBulb`](classes/domotique.md#rgblightbulb) |
| [Surveillance](classes/surveillance.md) | [`Monitor`](classes/surveillance.md#monitor), [`DomicileMonitor`](classes/surveillance.md#domicilemonitor), [`EventMonitor`](classes/surveillance.md#eventmonitor), [`HomeAutomationDeviceMonitor`](classes/surveillance.md#homeautomationdevicemonitor), [`MeasureMonitor`](classes/surveillance.md#measuremonitor), [`ModMonitor`](classes/surveillance.md#modmonitor), [`NetworkMonitor`](classes/surveillance.md#networkmonitor), [`PlaceMonitor`](classes/surveillance.md#placemonitor), [`ProcessMonitor`](classes/surveillance.md#processmonitor), [`ProgrammedTaskMonitor`](classes/surveillance.md#programmedtaskmonitor), [`ProtocolMonitor`](classes/surveillance.md#protocolmonitor), [`ScenarioMonitor`](classes/surveillance.md#scenariomonitor), [`SystemMonitor`](classes/surveillance.md#systemmonitor), [`UserMonitor`](classes/surveillance.md#usermonitor), [`ApplicationMonitor`](classes/surveillance.md#applicationmonitor) |
| [Réseau](classes/reseau.md) | [`Host`](classes/reseau.md#host), [`HostPairing`](classes/reseau.md#hostpairing), [`HostPairingConsole`](classes/reseau.md#hostpairingconsole), [`Message`](classes/reseau.md#message), [`NetworkClient`](classes/reseau.md#networkclient), [`NetworkServer`](classes/reseau.md#networkserver), [`ServerClient`](classes/reseau.md#serverclient), [`ExternalHost`](classes/reseau.md#externalhost), [`HostPairingReceiver`](classes/reseau.md#hostpairingreceiver), [`HostPairingSender`](classes/reseau.md#hostpairingsender), [`NetworkTool`](classes/reseau.md#networktool), [`SennaHost`](classes/reseau.md#sennahost), [`HostPairingTool`](classes/reseau.md#hostpairingtool), [`NetworkDiscoveryTool`](classes/reseau.md#networkdiscoverytool) |
| [Interface graphique et tactile](classes/graphique.md) | [`GraphicElement`](classes/graphique.md#graphicelement), [`GraphicTheme`](classes/graphique.md#graphictheme), [`GraphicContainer`](classes/graphique.md#graphiccontainer), [`GraphicDisplay`](classes/graphique.md#graphicdisplay), [`GraphicInput`](classes/graphique.md#graphicinput), [`GraphicPart`](classes/graphique.md#graphicpart), [`GraphicThemeManager`](classes/graphique.md#graphicthememanager), [`GraphicThemeTool`](classes/graphique.md#graphicthemetool), [`KeyboardTool`](classes/graphique.md#keyboardtool), [`PictureTool`](classes/graphique.md#picturetool), [`QtTool`](classes/graphique.md#qttool), [`TouchTool`](classes/graphique.md#touchtool), [`ArcPart`](classes/graphique.md#arcpart), [`BackgroundPart`](classes/graphique.md#backgroundpart), [`Banner`](classes/graphique.md#banner), [`Button`](classes/graphique.md#button), [`CalendarInput`](classes/graphique.md#calendarinput), [`Card`](classes/graphique.md#card), [`ChoiceInput`](classes/graphique.md#choiceinput), [`CirclePart`](classes/graphique.md#circlepart), [`ColorPicker`](classes/graphique.md#colorpicker), [`ColorWheelPart`](classes/graphique.md#colorwheelpart), [`Curve`](classes/graphique.md#curve), [`CurvePart`](classes/graphique.md#curvepart), [`Gauge`](classes/graphique.md#gauge), [`GraphicWindow`](classes/graphique.md#graphicwindow), [`HomeAutomationDeviceValueEditor`](classes/graphique.md#homeautomationdevicevalueeditor), [`Label`](classes/graphique.md#label), [`LockScreen`](classes/graphique.md#lockscreen), [`PinPad`](classes/graphique.md#pinpad), [`SideBar`](classes/graphique.md#sidebar), [`SideBarHandle`](classes/graphique.md#sidebarhandle), [`Slider`](classes/graphique.md#slider), [`StatusLight`](classes/graphique.md#statuslight), [`TextInput`](classes/graphique.md#textinput), [`TextPart`](classes/graphique.md#textpart), [`TopPanel`](classes/graphique.md#toppanel), [`TopPanelHandle`](classes/graphique.md#toppanelhandle), [`VirtualKeyboard`](classes/graphique.md#virtualkeyboard), [`WindowCard`](classes/graphique.md#windowcard), [`AlertBanner`](classes/graphique.md#alertbanner), [`ApplicationWidget`](classes/graphique.md#applicationwidget), [`BarGauge`](classes/graphique.md#bargauge), [`BorderPart`](classes/graphique.md#borderpart), [`ColorLinePart`](classes/graphique.md#colorlinepart), [`ElementGrid`](classes/graphique.md#elementgrid), [`IconButton`](classes/graphique.md#iconbutton), [`IconPart`](classes/graphique.md#iconpart), [`LightPart`](classes/graphique.md#lightpart), [`MultipleChoiceInput`](classes/graphique.md#multiplechoiceinput), [`NumberInput`](classes/graphique.md#numberinput), [`PagedWindow`](classes/graphique.md#pagedwindow), [`PasswordInput`](classes/graphique.md#passwordinput), [`RoundGauge`](classes/graphique.md#roundgauge), [`ShadowPart`](classes/graphique.md#shadowpart), [`SwitchButton`](classes/graphique.md#switchbutton), [`TaskBar`](classes/graphique.md#taskbar), [`HomeAutomationDeviceEditor`](classes/graphique.md#homeautomationdeviceeditor), [`KeyboardKey`](classes/graphique.md#keyboardkey), [`MeasureHistoryCard`](classes/graphique.md#measurehistorycard), [`ScenarioActionsEditor`](classes/graphique.md#scenarioactionseditor), [`TaskBarButton`](classes/graphique.md#taskbarbutton), [`TaskBarWindow`](classes/graphique.md#taskbarwindow) |

## Valeurs partagées

[Toutes les valeurs de `globalValues`](valeurs.md) : durées, limites, ports, tailles maximales...

## Events et erreurs

| Page | Events | Erreurs |
| --- | --- | --- |
| [`application`](events/application.md) | 51 | 59 |
| [`applicationMonitor`](events/applicationMonitor.md) | 44 | 55 |
| [`applicationTool`](events/applicationTool.md) | 1 | 1 |
| [`backup`](events/backup.md) | 45 | 56 |
| [`base`](events/base.md) | 2 | 2 |
| [`bus`](events/bus.md) | 46 | 58 |
| [`bytesConfigFile`](events/bytesConfigFile.md) | 58 | 93 |
| [`bytesFile`](events/bytesFile.md) | 54 | 87 |
| [`bytesFileTool`](events/bytesFileTool.md) | 1 | 1 |
| [`bytesLogFile`](events/bytesLogFile.md) | 56 | 88 |
| [`bytesLogFileTool`](events/bytesLogFileTool.md) | 1 | 1 |
| [`childMode`](events/childMode.md) | 44 | 54 |
| [`class`](events/class.md) | 42 | 52 |
| [`classRegistry`](events/classRegistry.md) | 5 | 9 |
| [`configFile`](events/configFile.md) | 57 | 92 |
| [`domicile`](events/domicile.md) | 55 | 62 |
| [`domicileMonitor`](events/domicileMonitor.md) | 44 | 55 |
| [`domicileTool`](events/domicileTool.md) | 1 | 1 |
| [`elementManager`](events/elementManager.md) | 43 | 53 |
| [`elementStorage`](events/elementStorage.md) | 43 | 55 |
| [`encryptedConfigFile`](events/encryptedConfigFile.md) | 58 | 93 |
| [`encryptedFile`](events/encryptedFile.md) | 54 | 87 |
| [`encryptedFileTool`](events/encryptedFileTool.md) | 1 | 1 |
| [`encryptedLogFile`](events/encryptedLogFile.md) | 56 | 88 |
| [`encryptedLogFileTool`](events/encryptedLogFileTool.md) | 1 | 1 |
| [`encryptionTool`](events/encryptionTool.md) | 1 | 1 |
| [`event`](events/event.md) | 49 | 61 |
| [`eventMonitor`](events/eventMonitor.md) | 53 | 55 |
| [`exterior`](events/exterior.md) | 46 | 57 |
| [`externalHost`](events/externalHost.md) | 47 | 51 |
| [`externalProcess`](events/externalProcess.md) | 50 | 67 |
| [`file`](events/file.md) | 53 | 82 |
| [`fileTool`](events/fileTool.md) | 1 | 1 |
| [`folder`](events/folder.md) | 51 | 84 |
| [`folderTool`](events/folderTool.md) | 1 | 1 |
| [`graphicTheme`](events/graphicTheme.md) | 43 | 54 |
| [`graphicThemeTool`](events/graphicThemeTool.md) | 1 | 1 |
| [`homeAutomationDevice`](events/homeAutomationDevice.md) | 60 | 60 |
| [`homeAutomationDeviceMonitor`](events/homeAutomationDeviceMonitor.md) | 44 | 55 |
| [`homeAutomationDeviceTool`](events/homeAutomationDeviceTool.md) | 1 | 1 |
| [`homeAutomationDeviceValue`](events/homeAutomationDeviceValue.md) | 46 | 57 |
| [`homeAutomationManager`](events/homeAutomationManager.md) | 43 | 53 |
| [`host`](events/host.md) | 47 | 51 |
| [`hostPairing`](events/hostPairing.md) | 45 | 56 |
| [`hostPairingTool`](events/hostPairingTool.md) | 1 | 1 |
| [`interface`](events/interface.md) | 47 | 55 |
| [`jsonConfigFile`](events/jsonConfigFile.md) | 57 | 93 |
| [`jsonFile`](events/jsonFile.md) | 55 | 90 |
| [`jsonFileTool`](events/jsonFileTool.md) | 1 | 1 |
| [`jsonLogFile`](events/jsonLogFile.md) | 56 | 87 |
| [`jsonLogFileTool`](events/jsonLogFileTool.md) | 1 | 1 |
| [`keyboardTool`](events/keyboardTool.md) | 1 | 1 |
| [`logFile`](events/logFile.md) | 56 | 87 |
| [`logFileTool`](events/logFileTool.md) | 1 | 1 |
| [`measureHistory`](events/measureHistory.md) | 38 | 50 |
| [`measureHistoryStorage`](events/measureHistoryStorage.md) | 5 | 5 |
| [`measureHistoryTool`](events/measureHistoryTool.md) | 1 | 1 |
| [`measureMonitor`](events/measureMonitor.md) | 44 | 55 |
| [`message`](events/message.md) | 46 | 60 |
| [`mod`](events/mod.md) | 50 | 57 |
| [`modMonitor`](events/modMonitor.md) | 44 | 55 |
| [`modTool`](events/modTool.md) | 1 | 1 |
| [`monitor`](events/monitor.md) | 44 | 55 |
| [`networkClient`](events/networkClient.md) | 46 | 56 |
| [`networkDiscoveryTool`](events/networkDiscoveryTool.md) | 1 | 1 |
| [`networkMonitor`](events/networkMonitor.md) | 44 | 55 |
| [`networkServer`](events/networkServer.md) | 46 | 57 |
| [`networkTool`](events/networkTool.md) | 1 | 1 |
| [`note`](events/note.md) | 44 | 53 |
| [`notification`](events/notification.md) | 45 | 56 |
| [`notificationTool`](events/notificationTool.md) | 1 | 1 |
| [`operatingSystem`](events/operatingSystem.md) | 42 | 53 |
| [`operatingSystemTool`](events/operatingSystemTool.md) | 1 | 1 |
| [`passwordTool`](events/passwordTool.md) | 1 | 1 |
| [`person`](events/person.md) | 43 | 55 |
| [`personAuthorization`](events/personAuthorization.md) | 43 | 56 |
| [`personPreference`](events/personPreference.md) | 42 | 54 |
| [`pictureTool`](events/pictureTool.md) | 1 | 1 |
| [`place`](events/place.md) | 57 | 57 |
| [`placeMonitor`](events/placeMonitor.md) | 44 | 55 |
| [`placeTool`](events/placeTool.md) | 1 | 1 |
| [`process`](events/process.md) | 50 | 67 |
| [`processMonitor`](events/processMonitor.md) | 44 | 55 |
| [`processTool`](events/processTool.md) | 1 | 1 |
| [`processor`](events/processor.md) | 46 | 53 |
| [`processorTool`](events/processorTool.md) | 1 | 1 |
| [`programmedTask`](events/programmedTask.md) | 50 | 55 |
| [`programmedTaskManager`](events/programmedTaskManager.md) | 44 | 54 |
| [`programmedTaskMonitor`](events/programmedTaskMonitor.md) | 44 | 55 |
| [`programmedTaskTool`](events/programmedTaskTool.md) | 1 | 1 |
| [`protocol`](events/protocol.md) | 52 | 64 |
| [`protocolDevice`](events/protocolDevice.md) | 40 | 51 |
| [`protocolMonitor`](events/protocolMonitor.md) | 44 | 55 |
| [`qtTool`](events/qtTool.md) | 1 | 1 |
| [`ram`](events/ram.md) | 44 | 54 |
| [`ramTool`](events/ramTool.md) | 1 | 1 |
| [`room`](events/room.md) | 47 | 58 |
| [`scenario`](events/scenario.md) | 54 | 62 |
| [`scenarioAction`](events/scenarioAction.md) | 39 | 50 |
| [`scenarioCondition`](events/scenarioCondition.md) | 38 | 49 |
| [`scenarioMonitor`](events/scenarioMonitor.md) | 44 | 55 |
| [`scenarioTool`](events/scenarioTool.md) | 1 | 1 |
| [`scenarioTrigger`](events/scenarioTrigger.md) | 38 | 49 |
| [`secretKey`](events/secretKey.md) | 44 | 55 |
| [`secretKeyFile`](events/secretKeyFile.md) | 52 | 87 |
| [`secretKeyTool`](events/secretKeyTool.md) | 1 | 1 |
| [`sennaHost`](events/sennaHost.md) | 47 | 51 |
| [`sennaProcess`](events/sennaProcess.md) | 50 | 67 |
| [`serverClient`](events/serverClient.md) | 44 | 54 |
| [`shortcut`](events/shortcut.md) | 43 | 55 |
| [`system`](events/system.md) | 44 | 57 |
| [`systemComponent`](events/systemComponent.md) | 42 | 53 |
| [`systemMonitor`](events/systemMonitor.md) | 44 | 55 |
| [`systemStockage`](events/systemStockage.md) | 44 | 55 |
| [`systemStockageTool`](events/systemStockageTool.md) | 1 | 1 |
| [`systemTool`](events/systemTool.md) | 1 | 1 |
| [`timeTool`](events/timeTool.md) | 1 | 1 |
| [`timer`](events/timer.md) | 46 | 56 |
| [`tool`](events/tool.md) | 43 | 53 |
| [`touchTool`](events/touchTool.md) | 1 | 1 |
| [`user`](events/user.md) | 49 | 57 |
| [`userMonitor`](events/userMonitor.md) | 44 | 55 |
| [`userRight`](events/userRight.md) | 43 | 56 |
| [`userStorage`](events/userStorage.md) | 5 | 5 |
| [`userTool`](events/userTool.md) | 1 | 1 |
