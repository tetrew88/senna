"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileOperationEvents.domicileRenamed import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileRenamed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileRenamed

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileRenamed
    target = DomicileTarget()