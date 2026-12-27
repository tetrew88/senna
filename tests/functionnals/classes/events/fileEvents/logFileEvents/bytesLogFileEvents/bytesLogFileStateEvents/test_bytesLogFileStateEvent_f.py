"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStateEvents.bytesLogFileStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileStateEvent
    target = BytesLogFileTarget()
