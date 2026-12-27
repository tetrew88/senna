"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStorageEvents.bytesLogFileLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileLoaded
    target = BytesLogFileTarget()
