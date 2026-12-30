"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileOperationEvents.domicileStatusChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileStatusChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileStatusChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileStatusChanged
    target = DomicileTarget()