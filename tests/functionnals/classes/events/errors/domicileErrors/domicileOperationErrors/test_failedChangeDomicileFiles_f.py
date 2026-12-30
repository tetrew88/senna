"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileOperationErrors.failedChangeDomicileFiles import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeDomicileFiles_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeDomicileFiles

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeDomicileFiles
    target = DomicileTarget()