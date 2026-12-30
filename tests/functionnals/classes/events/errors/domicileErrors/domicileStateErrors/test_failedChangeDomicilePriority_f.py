"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.failedChangeDomicilePriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeDomicilePriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeDomicilePriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeDomicilePriority
    target = DomicileTarget()