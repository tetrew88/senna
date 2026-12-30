"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileOperationErrors.failedRenameDomicile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRenameDomicile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRenameDomicile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRenameDomicile
    target = DomicileTarget()