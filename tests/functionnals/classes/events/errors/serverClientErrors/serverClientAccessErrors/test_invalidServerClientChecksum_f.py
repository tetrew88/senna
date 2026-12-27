"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientAccessErrors.invalidServerClientChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidServerClientChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidServerClientChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidServerClientChecksum
    target = ServerClientTarget()
