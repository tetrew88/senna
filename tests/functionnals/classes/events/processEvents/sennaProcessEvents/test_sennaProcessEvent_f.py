"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessEvent
    target = SennaProcessTarget()
