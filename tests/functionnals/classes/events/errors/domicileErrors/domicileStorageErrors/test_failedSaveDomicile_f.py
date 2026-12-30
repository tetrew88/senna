"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStorageErrors.failedSaveDomicile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveDomicile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveDomicile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveDomicile
    target = DomicileTarget()