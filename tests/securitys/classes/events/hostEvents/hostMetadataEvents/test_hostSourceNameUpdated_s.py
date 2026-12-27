"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostMetadataEvents.hostSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostSourceNameUpdated
    target = HostTarget()
