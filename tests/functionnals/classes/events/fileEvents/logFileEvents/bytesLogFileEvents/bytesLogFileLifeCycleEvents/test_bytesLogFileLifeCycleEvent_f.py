"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileLifeCycleEvents.bytesLogFileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileLifeCycleEvent
    target = BytesLogFileTarget()
