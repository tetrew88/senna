"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessLifeCycleEvents.sennaProcessLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessLifeCycleEvent
    target = SennaProcessTarget()
