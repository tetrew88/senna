"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileEvent
    target = DomicileTarget()