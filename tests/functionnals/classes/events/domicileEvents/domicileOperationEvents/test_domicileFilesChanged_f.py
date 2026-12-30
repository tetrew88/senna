"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileOperationEvents.domicileFilesChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileFilesChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileFilesChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileFilesChanged
    target = DomicileTarget()