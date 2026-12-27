"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostMetadataEvents.hostSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostSourceNameUpdated
    target = HostTarget()
