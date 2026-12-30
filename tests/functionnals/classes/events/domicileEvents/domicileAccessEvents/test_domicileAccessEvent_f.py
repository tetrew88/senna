"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileAccessEvents.domicileAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileAccessEvent
    target = DomicileTarget()