"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileOperationEvents.domicilePlaceAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicilePlaceAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicilePlaceAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicilePlaceAdded
    target = DomicileTarget()