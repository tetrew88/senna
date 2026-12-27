"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientNotConform
    target = ServerClientTarget()
