"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileOperationEvents.domicileFilesChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileFilesChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileFilesChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileFilesChanged
    target = DomicileTarget()