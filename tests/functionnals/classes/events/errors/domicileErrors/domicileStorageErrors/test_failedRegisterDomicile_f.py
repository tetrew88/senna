"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStorageErrors.failedRegisterDomicile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterDomicile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterDomicile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterDomicile
    target = DomicileTarget()