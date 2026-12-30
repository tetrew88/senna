"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileOperationEvents.domicileFloorsCountChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileFloorsCountChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileFloorsCountChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileFloorsCountChanged
    target = DomicileTarget()