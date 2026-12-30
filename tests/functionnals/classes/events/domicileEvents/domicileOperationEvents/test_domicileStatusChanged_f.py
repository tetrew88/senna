"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileOperationEvents.domicileStatusChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileStatusChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileStatusChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileStatusChanged
    target = DomicileTarget()