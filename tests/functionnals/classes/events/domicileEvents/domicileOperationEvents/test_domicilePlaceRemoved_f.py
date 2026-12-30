"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileOperationEvents.domicilePlaceRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicilePlaceRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicilePlaceRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicilePlaceRemoved
    target = DomicileTarget()