"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.serverClientPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientPriorityError
    target = ServerClientTarget()
