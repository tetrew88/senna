"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientNotConform
    target = ServerClientTarget()
