"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStorageEvents.bytesLogFileStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileStorageEvent
    target = BytesLogFileTarget()
