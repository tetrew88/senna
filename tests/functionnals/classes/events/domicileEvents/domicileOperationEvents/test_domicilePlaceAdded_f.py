"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileOperationEvents.domicilePlaceAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicilePlaceAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicilePlaceAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicilePlaceAdded
    target = DomicileTarget()