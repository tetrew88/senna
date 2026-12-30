"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileOperationErrors.failedChangeDomicileFiles import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeDomicileFiles_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeDomicileFiles

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeDomicileFiles
    target = DomicileTarget()