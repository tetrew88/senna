"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileOperationEvents.domicileRenamed import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileRenamed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileRenamed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileRenamed
    target = DomicileTarget()