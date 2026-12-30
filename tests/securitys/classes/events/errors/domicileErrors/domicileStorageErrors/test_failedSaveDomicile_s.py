"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStorageErrors.failedSaveDomicile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveDomicile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveDomicile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveDomicile
    target = DomicileTarget()