"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileLifeCycleEvents.bytesFileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileLifeCycleEvent
    target = BytesFileTarget()
