"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStorageErrors.failedLoadDomicile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadDomicile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadDomicile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadDomicile
    target = DomicileTarget()