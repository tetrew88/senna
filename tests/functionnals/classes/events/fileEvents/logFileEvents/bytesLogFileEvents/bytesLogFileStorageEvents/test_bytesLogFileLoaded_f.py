"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStorageEvents.bytesLogFileLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileLoaded
    target = BytesLogFileTarget()
