"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageLifeCycleErrors.messageLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageLifeCycleError
    target = MessageTarget()
