"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileStateEvent
    target = DomicileTarget()