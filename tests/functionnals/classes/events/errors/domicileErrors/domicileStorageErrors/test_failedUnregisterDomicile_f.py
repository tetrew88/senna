"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStorageErrors.failedUnregisterDomicile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterDomicile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterDomicile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterDomicile
    target = DomicileTarget()