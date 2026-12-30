"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileStateEvent
    target = DomicileTarget()