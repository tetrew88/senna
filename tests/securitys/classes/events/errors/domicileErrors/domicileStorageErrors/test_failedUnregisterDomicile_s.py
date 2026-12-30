"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStorageErrors.failedUnregisterDomicile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterDomicile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterDomicile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterDomicile
    target = DomicileTarget()