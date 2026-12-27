"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileEvent
    target = BytesLogFileTarget()
