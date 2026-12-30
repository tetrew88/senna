"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileOperationEvents.domicilePlaceRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicilePlaceRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicilePlaceRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicilePlaceRemoved
    target = DomicileTarget()