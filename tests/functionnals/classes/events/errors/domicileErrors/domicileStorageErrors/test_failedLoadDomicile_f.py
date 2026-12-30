"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStorageErrors.failedLoadDomicile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadDomicile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadDomicile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadDomicile
    target = DomicileTarget()