"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileOperationErrors.failedRenameDomicile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRenameDomicile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRenameDomicile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRenameDomicile
    target = DomicileTarget()