"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStorageErrors.failedRegisterDomicile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterDomicile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterDomicile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterDomicile
    target = DomicileTarget()