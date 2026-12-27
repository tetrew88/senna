"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileLifeCycleEvents.bytesFileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileLifeCycleEvent
    target = BytesFileTarget()
