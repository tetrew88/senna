"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStateEvents.sennaProcessStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessStateEvent
    target = SennaProcessTarget()
