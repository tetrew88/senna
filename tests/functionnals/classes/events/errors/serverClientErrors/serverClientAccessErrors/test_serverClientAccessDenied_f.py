"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientAccessErrors.serverClientAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientAccessDenied
    target = ServerClientTarget()
