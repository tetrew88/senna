"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessLifeCycleEvents.sennaProcessLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessLifeCycleEvent
    target = SennaProcessTarget()
