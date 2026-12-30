"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileOperationEvents.domicileFloorsCountChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileFloorsCountChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileFloorsCountChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileFloorsCountChanged
    target = DomicileTarget()