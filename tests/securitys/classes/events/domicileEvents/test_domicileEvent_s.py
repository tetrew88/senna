"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileEvent
    target = DomicileTarget()