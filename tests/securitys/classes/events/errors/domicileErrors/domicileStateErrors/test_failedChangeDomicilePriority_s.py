"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.failedChangeDomicilePriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeDomicilePriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeDomicilePriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeDomicilePriority
    target = DomicileTarget()