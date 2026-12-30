"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileAccessEvents.domicileAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileAccessEvent
    target = DomicileTarget()